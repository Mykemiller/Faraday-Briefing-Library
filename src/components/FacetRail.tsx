"use client";

/**
 * The Shelf's left sidebar (Academy-style), 248px fixed: "The Full Shelf", THEATERS
 * (one item per faraday_themes theme, in briefings theater row order, whatever the status of
 * its briefs (BL3-02); names only — the COUNT-FREE brand rule supersedes the old facet count badges), YOUR SHELF ("Reserved Briefings" filters to selected;
 * "Director Room" links to /library/director for admitted reviewers only, FDY-579).
 * Active item: forest text, weight 600, 3px gold left rule.
 */
export type NavKey = "all" | "reserved" | `t:${string}`;

function Item({ active, label, onClick }: { active: boolean; label: string; onClick: () => void }) {
  return (
    <button
      type="button"
      onClick={onClick}
      aria-pressed={active}
      className={`block w-full text-left text-sm leading-[1.4] py-[5px] pl-[10px] border-l-[3px] hover:text-forest ${
        active ? "text-forest font-semibold border-gold" : "text-ink-soft border-transparent"
      }`}
    >
      {label}
    </button>
  );
}

function Header({ label }: { label: string }) {
  return (
    <div className="font-mono text-[10.5px] tracking-[1.8px] uppercase text-warm-gray pt-3.5 pb-1">{label}</div>
  );
}

export function FacetRail({
  theaters,
  navKey,
  onNav,
  directorHref = null,
}: {
  theaters: string[];
  /** Director Room link, passed only when the room's own gate admits this visitor. */
  directorHref?: string | null;
  navKey: NavKey;
  onNav: (key: NavKey) => void;
}) {
  return (
    <nav aria-label="Shelves" className="px-5">
      <Item active={navKey === "all"} label="The Full Shelf" onClick={() => onNav("all")} />
      <Header label="Theaters" />
      {theaters.map((t) => (
        <Item key={t} active={navKey === `t:${t}`} label={t} onClick={() => onNav(`t:${t}`)} />
      ))}
      <Header label="Your Shelf" />
      <Item active={navKey === "reserved"} label="Reserved Briefings" onClick={() => onNav("reserved")} />
      {directorHref ? (
        <a
          href={directorHref}
          data-testid="director-room-link"
          className="block w-full text-left text-sm leading-[1.4] py-[5px] pl-[10px] border-l-[3px] border-transparent text-ink-soft hover:text-forest"
        >
          Director Room
        </a>
      ) : null}
    </nav>
  );
}
