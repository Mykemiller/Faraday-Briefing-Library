import { notFound } from "next/navigation";
import { unstable_noStore as noStore } from "next/cache";
import type { Metadata } from "next";
import { directorGate } from "@/lib/director/context";
import { STATE_LABEL, awaiting, type DirectorState, type QueueItem } from "@/lib/director/model";

export const dynamic = "force-dynamic";
export const metadata: Metadata = { title: "Collections Director Room", robots: { index: false, follow: false } };

/**
 * /library/director — FDY-579 Collections Director Room: the queue of staged BL4 briefings awaiting a
 * reviewer's decision. Reviewers only (allow-list in the database); everyone else gets a 404.
 * The /library layout's beta gate has already run above this page.
 */
export default async function DirectorQueuePage({ searchParams }: { searchParams?: { view?: string } }) {
  noStore();
  const { ctx, access } = await directorGate();
  if (!access.allowed) notFound();

  const all = await ctx.store.listQueue();
  const showPublished = searchParams?.view === "published";
  const rows = showPublished ? all.filter((i) => i.state === "published") : awaiting(all);
  const counts = all.reduce<Record<string, number>>((m, i) => ((m[i.state] = (m[i.state] ?? 0) + 1), m), {});

  return (
    <main id="main" className="block max-w-6xl mx-auto px-4 py-8">
      <p className="font-mono text-[11px] tracking-widest uppercase text-amber">Reviewers only</p>
      <h1 className="font-serif font-bold text-3xl text-forest mt-1">Collections Director Room</h1>
      <div className="double-rule mt-2 mb-3" />
      <p className="text-sm text-ink-soft max-w-3xl">
        Staged briefings waiting for a decision. Open one to read it beside its verification card, then
        either <strong>Publish</strong> it to the shelf or <strong>Provide feedback</strong> to send it back to the
        pipeline. Nothing here publishes on its own.
      </p>
      {ctx.config.fixtures ? (
        <p className="mt-3 inline-block font-mono text-xs bg-cream-dark text-ink px-2 py-1 rounded-sm" data-testid="fixture-banner">
          Fixture mode: sample briefings, nothing is written to the database.
        </p>
      ) : null}

      <ul className="flex flex-wrap gap-2 mt-5 text-xs font-mono" aria-label="Queue summary">
        {(["ready", "awaiting_fact_check", "fact_check_failed", "changes_requested", "published"] as DirectorState[]).map((s) => (
          <li key={s} className="border border-hairline rounded-sm px-2 py-1 bg-sidebar">
            {STATE_LABEL[s]} <span className="font-semibold">{counts[s] ?? 0}</span>
          </li>
        ))}
      </ul>

      <nav className="mt-5 flex gap-4 text-sm" aria-label="Queue view">
        <a href="/library/director" className={showPublished ? "text-ink-soft underline" : "font-semibold text-forest"} aria-current={showPublished ? undefined : "page"}>
          Awaiting sign-off ({awaiting(all).length})
        </a>
        <a href="/library/director?view=published" className={showPublished ? "font-semibold text-forest" : "text-ink-soft underline"} aria-current={showPublished ? "page" : undefined}>
          Published ({counts.published ?? 0})
        </a>
      </nav>

      {rows.length === 0 ? (
        <p className="mt-8 text-sm text-ink-soft">{showPublished ? "Nothing published from this room yet." : "The queue is empty."}</p>
      ) : (
        <div className="mt-4 overflow-x-auto">
          <table className="w-full text-sm border-collapse" data-testid="director-queue">
            <thead>
              <tr className="text-left text-xs font-mono uppercase tracking-wide text-warm-gray border-b border-hairline">
                <th className="py-2 pr-3">Title</th>
                <th className="py-2 pr-3">Company</th>
                <th className="py-2 pr-3">Tier</th>
                <th className="py-2 pr-3">G1</th>
                <th className="py-2 pr-3">Fact check</th>
                <th className="py-2 pr-3">Status</th>
                <th className="py-2 pr-3">Date</th>
              </tr>
            </thead>
            <tbody>{rows.map((i) => <QueueRow key={i.bl4BriefId} item={i} />)}</tbody>
          </table>
        </div>
      )}
    </main>
  );
}

function QueueRow({ item: i }: { item: QueueItem }) {
  const date = (i.publishedAt ?? i.g1PassedAt ?? i.asOf ?? "").slice(0, 10);
  const fact = i.g3Result === "running" ? "running" : `${i.g3Result}${i.openFindings ? ` · ${i.openFindings} open` : ""}`;
  return (
    <tr className="border-b border-hairline align-top hover:bg-cream">
      <td className="py-2 pr-3">
        <a href={`/library/director/${i.bl4BriefId}`} className="font-serif font-semibold text-forest underline decoration-gold/60">
          {i.title}
        </a>
        {i.source === "template" ? <span className="ml-2 font-mono text-[10px] text-amber">TEMPLATE</span> : null}
      </td>
      <td className="py-2 pr-3">{i.company ?? "—"}</td>
      <td className="py-2 pr-3 capitalize">{i.tier}</td>
      <td className="py-2 pr-3 font-mono text-xs">{i.g1Result ?? "—"}</td>
      <td className={`py-2 pr-3 font-mono text-xs ${i.g3Result === "FAIL" ? "text-[#a33a1f]" : i.g3Result === "PASS" ? "text-[#2f6b3a]" : "text-warm-gray"}`}>{fact}</td>
      <td className="py-2 pr-3 text-xs">{STATE_LABEL[i.state]}</td>
      <td className="py-2 pr-3 font-mono text-xs whitespace-nowrap">{date || "—"}</td>
    </tr>
  );
}
