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


def hunks(a, b):
    """(old_chunk, new_chunk) replacements turning a into b; each old chunk is unique in the text at its turn."""
    ta, tb = tokens(a), tokens(b)
    sm = difflib.SequenceMatcher(None, ta, tb, autojunk=False)
    ops = [op for op in sm.get_opcodes() if op[0] != "equal"]
    # merge opcodes that are close together
    merged = []
    for op in ops:
        if merged and op[1] - merged[-1][2] <= 6:
            merged[-1] = ("replace", merged[-1][1], op[2], merged[-1][3], op[4])
        else:
            merged.append(op)
    out, cur = [], a
    for _, i1, i2, j1, j2 in merged:
        lo, hi = i1, i2
        while True:
            old = "".join(ta[lo:hi])
            new = "".join(ta[lo:i1]) + "".join(tb[j1:j2]) + "".join(ta[i2:hi])
            if old and cur.count(old) == 1:
                break
            lo, hi = max(0, lo - 1), min(len(ta), hi + 1)
        cur = cur.replace(old, new, 1)
        out.append((old, new))
    return out, cur


def hunks_line_first(a, b):
    """Same contract as hunks(), for pages where a whole-page token diff is too slow: diff by lines first, then by
    tokens inside each changed block of lines."""
    la, lb = a.splitlines(keepends=True), b.splitlines(keepends=True)
    sm = difflib.SequenceMatcher(None, la, lb, autojunk=False)
    out, cur = [], a
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            continue
        oa, ob = "".join(la[i1:i2]), "".join(lb[j1:j2])
        if oa and ob:
            hs, res = hunks(oa, ob)  # token diff inside the changed block only
            assert res == ob
            for o, n in hs:
                lo = 0
                while cur.count(o) != 1:  # widen with surrounding block text until unique in the page
                    k = oa.find(o)
                    lo += 40
                    o2 = oa[max(0, k - lo):k + len(o) + lo]
                    n = o2.replace(o, n, 1) if o2.count(o) == 1 else None
                    assert n is not None, "could not make a hunk unique"
                    o = o2
                cur = cur.replace(o, n, 1)
                oa = oa.replace(o, n, 1)
                out.append((o, n))
        else:
            # pure insert or delete of whole lines: anchor on the previous line
            prev = la[i1 - 1] if i1 > 0 else ""
            o = prev + oa
            n = prev + ob
            assert cur.count(o) == 1, "line anchor not unique"
            cur = cur.replace(o, n, 1)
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
    a = ap.parse_args()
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
