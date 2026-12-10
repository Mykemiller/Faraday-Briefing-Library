"use client";
// FDY-579 — the two controls. Publish asks for confirmation in place before it sends the literal
// confirmation; the button disables while a request is in flight, and the server is idempotent anyway
// (one publish per briefing version, repeats replay). Feedback carries one idempotency key per draft,
// so a double submit stores one comment.
import { useState, useTransition } from "react";
import { useRouter } from "next/navigation";
import { feedbackAction, publishAction, type ActionOutcome } from "./actions";

const newKey = () => (globalThis.crypto?.randomUUID?.() ?? `${Date.now()}-${Math.random().toString(36).slice(2)}`);

export function DirectorControls(props: { bl4BriefId: string; title: string; publishBlockedReason: string | null; published: boolean; superseded?: boolean }) {
  const router = useRouter();
  const [pending, start] = useTransition();
  const [confirming, setConfirming] = useState(false);
  const [outcome, setOutcome] = useState<ActionOutcome | null>(null);
  const [comment, setComment] = useState("");
  const [key, setKey] = useState(newKey);
  const [mode, setMode] = useState<"idle" | "feedback">("idle");

  const doPublish = () =>
    start(async () => {
      const r = await publishAction(props.bl4BriefId, "PUBLISH");
      setOutcome(r);
      setConfirming(false);
      router.refresh();
    });

  const doFeedback = () =>
    start(async () => {
      const r = await feedbackAction(props.bl4BriefId, comment, key);
      setOutcome(r);
      if (r.ok) {
        setComment("");
        setKey(newKey());
        setMode("idle");
        router.refresh();
      }
    });

  const blocked = props.publishBlockedReason;
  return (
    <section aria-label="Decision" className="border border-gold/60 rounded-sm p-3 bg-warm-white">
      <h2 className="font-mono text-[11px] tracking-widest uppercase text-warm-gray mb-2">Decision</h2>

      {!confirming ? (
        <div className="flex flex-wrap gap-2">
          {/* FDY-594: a superseded version has no Publish button at all (the RPC refuses it anyway). */}
          {!props.superseded ? (
            <button
              type="button"
              onClick={() => { setOutcome(null); setConfirming(true); }}
              disabled={pending || Boolean(blocked)}
              className="bg-forest text-warm-white font-semibold text-sm px-4 py-2 rounded-sm disabled:opacity-40 disabled:cursor-not-allowed"
              data-testid="publish-button"
            >
              Publish
            </button>
          ) : null}
          {!props.published ? (
            <button
              type="button"
              onClick={() => { setOutcome(null); setMode(mode === "feedback" ? "idle" : "feedback"); }}
              disabled={pending}
              className="border border-forest text-forest font-semibold text-sm px-4 py-2 rounded-sm disabled:opacity-40"
              data-testid="feedback-button"
              aria-expanded={mode === "feedback"}
            >
              Provide feedback
            </button>
          ) : null}
        </div>
      ) : (
        <div role="alertdialog" aria-label="Confirm publish" className="bg-cream-dark rounded-sm p-3 text-sm">
          <p>Publish <strong>{props.title}</strong> to the Briefing Library? It goes on the shelf at its next sync. This room cannot unpublish it.</p>
          <div className="flex gap-2 mt-3">
            <button type="button" onClick={doPublish} disabled={pending} className="bg-forest text-warm-white font-semibold px-3 py-1.5 rounded-sm disabled:opacity-40" data-testid="confirm-publish">
              {pending ? "Publishing…" : "Yes, publish"}
            </button>
            <button type="button" onClick={() => setConfirming(false)} disabled={pending} className="underline text-ink-soft px-2">Cancel</button>
          </div>
        </div>
      )}
      {blocked && !props.published ? <p className="text-xs text-ink-soft mt-2" data-testid="publish-blocked">{blocked}</p> : null}

      {mode === "feedback" && !confirming ? (
        <div className="mt-3">
          <label htmlFor="director-feedback" className="block text-xs text-warm-gray mb-1">
            What should change? The pipeline reads this; the briefing stays unpublished.
          </label>
          <textarea
            id="director-feedback"
            value={comment}
            onChange={(e) => setComment(e.target.value)}
            rows={5}
            maxLength={10000}
            className="w-full border border-warm-gray-2 rounded-sm p-2 text-sm bg-white"
            data-testid="feedback-text"
          />
          <button type="button" onClick={doFeedback} disabled={pending || !comment.trim()} className="mt-2 bg-amber text-warm-white font-semibold text-sm px-3 py-1.5 rounded-sm disabled:opacity-40" data-testid="feedback-submit">
            {pending ? "Saving…" : "Send feedback"}
          </button>
        </div>
      ) : null}

      {outcome ? (
        <p role="status" className={`text-sm mt-3 ${outcome.ok ? "text-[#2f6b3a]" : "text-[#a33a1f]"}`} data-testid="director-outcome">{outcome.message}</p>
      ) : null}
    </section>
  );
}
