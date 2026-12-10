import { notFound } from "next/navigation";
import { unstable_noStore as noStore } from "next/cache";
import type { Metadata } from "next";
import { requireDirector } from "@/lib/director/context";
import { STATE_LABEL, UUID_RE, publishBlocker, supersededHref, supersededText } from "@/lib/director/model";
import { DirectorControls } from "../DirectorControls";

export const dynamic = "force-dynamic";
export const metadata: Metadata = { title: "Director Room · Reader", robots: { index: false, follow: false } };

/**
 * /library/director/[id] — FDY-579 reader: the staged briefing's full rendered HTML in a sandboxed
 * iframe (scripts allowed for its charts, but an opaque origin: no cookies, no access to this page),
 * the verification card beside it (sandboxed with no permissions at all), and the two controls.
 */
export default async function DirectorReaderPage({ params }: { params: { id: string } }) {
  noStore();
  const { ctx } = await requireDirector(`/library/director/${UUID_RE.test(params.id) ? params.id : ""}`);
  if (!UUID_RE.test(params.id)) notFound();
  const item = await ctx.store.getItem(params.id);
  if (!item) notFound();
  const superseded = item.state === "superseded";
  const newer = supersededHref(item);

  return (
    <main id="main" className="block max-w-[1400px] mx-auto px-4 py-6">
      <a href="/library/director" className="font-mono text-xs text-gold underline">← back to the queue</a>
      <div className="flex flex-wrap items-baseline gap-x-4 gap-y-1 mt-2">
        <h1 className="font-serif font-bold text-2xl text-forest">{item.title}</h1>
        <span className="font-mono text-xs text-warm-gray">
          {item.company} · {item.tier} · v{item.version} · as of {item.asOf ?? "—"}
        </span>
        <span className="font-mono text-xs border border-hairline rounded-sm px-2 py-0.5 bg-sidebar" data-testid="director-state">
          {STATE_LABEL[item.state]}
        </span>
      </div>
      <div className="double-rule mt-2 mb-4" />
      {superseded ? (
        <p role="note" className="mb-4 border border-gold/60 bg-cream-dark rounded-sm px-3 py-2 text-sm" data-testid="superseded-banner">
          <strong>{supersededText(item)}</strong>
          {newer ? (
            <>
              {" — "}
              <a href={newer} className="underline text-forest font-semibold" data-testid="superseded-link">open v{item.supersededBy?.version}</a>
            </>
          ) : null}
          . This version can no longer be published.
        </p>
      ) : null}

      <div className="grid grid-cols-1 lg:grid-cols-[minmax(0,1fr)_380px] gap-5">
        <section aria-label="Staged briefing" className="min-w-0">
          {item.html ? (
            <iframe
              title={`Staged briefing: ${item.title}`}
              srcDoc={item.html}
              sandbox="allow-scripts"
              referrerPolicy="no-referrer"
              className="w-full h-[82vh] border border-hairline bg-white rounded-sm"
              data-testid="briefing-frame"
            />
          ) : (
            <div className="border border-hairline rounded-sm p-6 text-sm text-ink-soft bg-cream">
              No rendered page is stored for this version
              {item.source === "template" ? " (the reviewed template lives at docs/bl4/template/corning-optical.index.html)" : ""}.
              Read the verification card before deciding.
            </div>
          )}
        </section>

        <aside className="flex flex-col gap-4" aria-label="Verification and decision">
          <section aria-label="Verification card">
            <h2 className="font-mono text-[11px] tracking-widest uppercase text-warm-gray mb-1">Verification card</h2>
            {item.cardHtml ? (
              <iframe title={`Verification card: ${item.title}`} srcDoc={item.cardHtml} sandbox="" referrerPolicy="no-referrer"
                className="w-full h-[300px] border border-hairline bg-white rounded-sm" data-testid="card-frame" />
            ) : (
              <p className="text-sm text-ink-soft">No card built yet.</p>
            )}
            <dl className="grid grid-cols-[auto_1fr] gap-x-3 gap-y-1 text-xs mt-2">
              <dt className="text-warm-gray">G1</dt><dd className="font-mono">{item.g1Result ?? "—"}</dd>
              <dt className="text-warm-gray">Fact check</dt><dd className="font-mono">{item.g3Result}{item.openFindings ? ` · ${item.openFindings} open findings` : ""}</dd>
              <dt className="text-warm-gray">Signed</dt><dd className="font-mono">{item.signed ? `yes · ${item.signedBy ?? ""}` : "no"}</dd>
              <dt className="text-warm-gray">Library row</dt><dd className="font-mono">{item.liveStatus ?? "—"}</dd>
            </dl>
          </section>

          <DirectorControls
            bl4BriefId={item.bl4BriefId}
            title={item.title}
            publishBlockedReason={publishBlocker(item)}
            published={item.state === "published"}
            superseded={superseded}
          />

          <section aria-label="Feedback history">
            <h2 className="font-mono text-[11px] tracking-widest uppercase text-warm-gray mb-1">Feedback on this version</h2>
            {item.feedback.length === 0 ? (
              <p className="text-xs text-ink-soft">None yet.</p>
            ) : (
              <ul className="flex flex-col gap-2" data-testid="feedback-list">
                {item.feedback.map((f) => (
                  <li key={f.id} className="border border-hairline rounded-sm p-2 bg-cream text-sm">
                    <p className="whitespace-pre-wrap">{f.comment}</p>
                    <p className="font-mono text-[10px] text-warm-gray mt-1">
                      {f.reviewerEmail} · {f.createdAt.slice(0, 16).replace("T", " ")} UTC · {f.status === "open" ? "changes requested" : "addressed"}
                    </p>
                  </li>
                ))}
              </ul>
            )}
          </section>
        </aside>
      </div>
    </main>
  );
}
