#!/usr/bin/env python3
"""BL4-11 — print the SQL that stores a re-rendered briefing as a NEW bl4_briefs version, built from the stored
previous version inside Postgres so the 170 KB page never travels whole.

  python3 scripts/bl4/BL4-11-store-sql.py --old <old.html> --new <new.html> --src-id <bl4_briefs id of the stored
      version> --briefing-id <standard/profile briefings id> --version <n> [--ref-id <bl4_briefs id whose inlined
      figure script is current>] [--js-literal]

The statement:
  1. reads the stored version and asserts md5(html) = md5(old.html) (the page we diffed against);
  2. swaps the inlined figure script for the current one (from --ref-id, or a literal with --js-literal);
  3. applies asserted text replacements (each old chunk occurs exactly once at its turn, checked here first);
  4. inserts the new row only if md5 of the result equals md5(new.html); spec = the page's own embedded
     <script id="brief-spec"> JSON, so the stored spec and the page cannot disagree;
  5. returns the new id and both md5s for read-back.
Nothing is updated or deleted; a mismatch inserts nothing.
"""
import argparse, difflib, hashlib, re, sys

SPEC_OPEN = '<script type="application/json" id="brief-spec">'


def md5(s):
    return hashlib.md5(s.encode("utf-8")).hexdigest()


def js_block(h):
    s = h.index("<script>") + len("<script>")
    return s, h.index("</script>", s)


def lit(s):
    tag = "$bl4$"
    assert tag not in s
    return f"{tag}{s}{tag}"


TOKEN_RE = re.compile(r'[^",;<>{}\[\]\n]*[",;<>{}\[\]\n]?')


def tokens(s):
    return [t for t in TOKEN_RE.findall(s) if t]


AUTOJUNK = False  # --fast turns difflib's popularity heuristic on; the local replay assert still guards the result


def hunks(a, b):
    """(old_chunk, new_chunk) replacements turning a into b; each old chunk is unique in the text at its turn."""
    ta, tb = tokens(a), tokens(b)
    sm = difflib.SequenceMatcher(None, ta, tb, autojunk=AUTOJUNK)
    ops = [op for op in sm.get_opcodes() if op[0] != "equal"]
    # merge opcodes that are close together
    merged = []
    for op in ops:
        if merged and op[1] - merged[-1][2] <= 6:
            merged[-1] = ("replace", merged[-1][1], op[2], merged[-1][3], op[4])
        else:
            merged.append(op)
    # Widen each chunk with the CURRENT text around its position: widening by token index against the original
    # text never terminates once an earlier replacement sits inside the widened span.
    pref = [0]
    for t in ta:
        pref.append(pref[-1] + len(t))
    out, cur, delta = [], a, 0
    for _, i1, i2, j1, j2 in merged:
        pos = pref[i1] + delta
        old, new = a[pref[i1]:pref[i2]], "".join(tb[j1:j2])
        assert cur[pos:pos + len(old)] == old
        while not old or cur.count(old) != 1:
            left, right = cur[max(0, pos - 24):pos], cur[pos + len(old):pos + len(old) + 24]
            if not left and not right:
                raise SystemExit("cannot make a hunk unique")
            old, new, pos = left + old + right, left + new + right, pos - len(left)
        cur = cur[:pos] + new + cur[pos + len(old):]
        delta += len(new) - len(old)
        out.append((old, new))
    return out, cur


def _widen(cur, pos, old, new, step=24):
    """Widen (old, new) at position pos with the current text until old is unique in cur."""
    while not old or cur.count(old) != 1:
        left, right = cur[max(0, pos - step):pos], cur[pos + len(old):pos + len(old) + step]
        if not left and not right:
            raise SystemExit("cannot make a hunk unique")
        old, new, pos = left + old + right, left + new + right, pos - len(left)
    return pos, old, new


def block_hunks(a, b, limit=8000):
    """hunks() for one changed block; a long block is first diffed by comma-separated segments so the token diff
    only runs on the segments that changed. Each returned old chunk is unique in the block at its turn."""
    if len(a) + len(b) <= limit:
        return hunks(a, b)
    sa, sb = re.findall(r"[^,]*,?", a)[:-1], re.findall(r"[^,]*,?", b)[:-1]
    assert "".join(sa) == a and "".join(sb) == b
    pref = [0]
    for t in sa:
        pref.append(pref[-1] + len(t))
    sm = difflib.SequenceMatcher(None, sa, sb, autojunk=False)
    out, cur, delta = [], a, 0
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            continue
        start = pref[i1] + delta
        o_seg, n_seg = a[pref[i1]:pref[i2]], "".join(sb[j1:j2])
        sub = hunks(o_seg, n_seg)[0] if o_seg and n_seg else [(o_seg, n_seg)]
        seg_len = len(o_seg)
        for so, sn in sub:
            k = cur.find(so, start, start + seg_len) if so else start
            assert k >= 0
            pos, wo, wn = _widen(cur, k, so, sn)
            cur = cur[:pos] + wn + cur[pos + len(wo):]
            seg_len += len(sn) - len(so)
            out.append((wo, wn))
        delta += len(n_seg) - len(o_seg)
    assert cur == b
    return out, cur


def hunks_line_first(a, b):
    """Same contract as hunks(), for pages where a whole-page token diff is too slow: diff by lines first, then by
    tokens inside each changed block (long blocks by comma segments first). A hunk that is not unique in the page is
    widened with the page text around its actual position, so widening always terminates."""
    la, lb = a.splitlines(keepends=True), b.splitlines(keepends=True)
    sm = difflib.SequenceMatcher(None, la, lb, autojunk=False)
    out, cur = [], a
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            continue
        base = len("".join(lb[:j1]))  # edits run in order, so cur = new[:base] + old[from this block on]
        oa, ob = "".join(la[i1:i2]), "".join(lb[j1:j2])
        if oa and ob:
            hs, res = block_hunks(oa, ob)
            assert res == ob
        else:
            hs = [(oa, ob)]
        blk_len = len(oa)
        for o, n in hs:
            k = cur.find(o, base, base + blk_len) if o else 0
            assert k >= 0, "hunk not found in its block"
            pos = k
            while not o or cur.count(o) != 1:  # widen 40 characters each side, from the page itself
                left, right = cur[max(0, pos - 40):pos], cur[pos + len(o):pos + len(o) + 40]
                if not left and not right:
                    raise SystemExit("cannot make a hunk unique")
                o, n, pos = left + o + right, left + n + right, pos - len(left)
            cur = cur[:pos] + n + cur[pos + len(o):]
            blk_len += len(n) - len(o)
            base = min(base, pos)
            blk_len = max(blk_len, 0) + (k - pos if pos < k else 0)
            out.append((o, n))
    return out, cur


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--old", required=True)
    ap.add_argument("--new", required=True)
    ap.add_argument("--src-id", required=True)
    ap.add_argument("--briefing-id", required=True)
    ap.add_argument("--version", type=int, required=True)
    ap.add_argument("--ref-id")
    ap.add_argument("--js-literal", action="store_true")
    ap.add_argument("--no-swap", action="store_true", help="diff the inlined script too instead of swapping it in")
    ap.add_argument("--line-first", action="store_true", help="diff by lines first (for pages where the token diff is slow)")
    ap.add_argument("--fast", action="store_true", help="let difflib skip very common tokens (much faster on large pages)")
    a = ap.parse_args()
    global AUTOJUNK
    AUTOJUNK = a.fast
    old, new = open(a.old, encoding="utf-8").read(), open(a.new, encoding="utf-8").read()
    os_, oe = js_block(old)
    ns, ne = js_block(new)
    js_new = new[ns:ne]
    mid = old if a.no_swap else old[:os_] + js_new + old[oe:]
    hs, res = (hunks_line_first if a.line_first else hunks)(mid, new)
    # replay exactly as Postgres will (replace() replaces every occurrence; each chunk is unique at its turn)
    cur = mid
    for o, n in hs:
        assert cur.count(o) == 1
        cur = cur.replace(o, n)
    assert cur == new == res, "local replay does not reproduce the new page"
    js_expr = "null" if a.no_swap else lit(js_new) if a.js_literal else (
        f"(select substring(r.html from '<script>(.*?)</script>') from public.bl4_briefs r where r.id = '{a.ref_id}')")
    expr = "m.h"
    for o, n in hs:
        expr = f"replace({expr}, {lit(o)}, {lit(n)})"
    sql = f"""-- BL4-11 new version {a.version} of bl4_briefs {a.src_id}: {len(hs)} replacements, script swap, md5 {md5(new)}
with src as (
  select x.* from public.bl4_briefs x where x.id = '{a.src_id}' and md5(x.html) = '{md5(old)}'
),
js as (select {js_expr} as j),
mid as (
  select src.*, case when js.j is null then src.html else overlay(src.html placing js.j from position('<script>' in src.html) + 8
                        for length(substring(src.html from '<script>(.*?)</script>'))) end as h
  from src, js
),
pat as (select m.*, {expr} as nh from mid m),
ins as (
  insert into public.bl4_briefs (company_uid, briefing_id, version, tier, as_of, spec, html, g1_result)
  select p.company_uid, '{a.briefing_id}', {a.version}, p.tier, (substring(p.nh from '{SPEC_OPEN}(.*?)</script>')::jsonb ->> 'as_of')::date,
         substring(p.nh from '{SPEC_OPEN}(.*?)</script>')::jsonb, p.nh, 'PASS'
  from pat p where md5(p.nh) = '{md5(new)}'
  returning id, md5(html) as html_md5, md5(spec::text) as spec_md5, version
)
select * from ins;"""
    print(sql)
    print(f"-- replacements={len(hs)} sql_bytes={len(sql.encode())}", file=sys.stderr)


if __name__ == "__main__":
    main()
