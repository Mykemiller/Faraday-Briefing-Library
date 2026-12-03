"use server";
// FDY-579 — the room's two server actions. Each re-resolves identity and re-checks the allow-list
// (publishBrief / submitFeedback), and the database RPC checks a third time. A client can call these
// directly; nothing about the button being visible is trusted.
import { revalidatePath } from "next/cache";
import { directorContext } from "@/lib/director/context";
import { publishBrief, submitFeedback } from "@/lib/director/service";
import { reasonText } from "@/lib/director/model";

export interface ActionOutcome {
  ok: boolean;
  message: string;
  replayed?: boolean;
}

export async function publishAction(bl4BriefId: string, confirm: string): Promise<ActionOutcome> {
  const r = await publishBrief(await directorContext(), bl4BriefId, confirm);
  if (r.ok) {
    revalidatePath("/library/director");
    revalidatePath(`/library/director/${bl4BriefId}`);
    return { ok: true, replayed: Boolean(r.replayed), message: r.replayed ? "Already published by an earlier click; nothing was done twice." : "Published. The shelf picks it up on its next sync." };
  }
  return { ok: false, message: reasonText(String(r.reason)) };
}

export async function feedbackAction(bl4BriefId: string, comment: string, idempotencyKey: string): Promise<ActionOutcome> {
  const r = await submitFeedback(await directorContext(), bl4BriefId, comment, idempotencyKey);
  if (r.ok) {
    revalidatePath("/library/director");
    revalidatePath(`/library/director/${bl4BriefId}`);
    return { ok: true, replayed: Boolean(r.replayed), message: "Feedback saved. This version is marked “changes requested” and stays unpublished." };
  }
  return { ok: false, message: reasonText(String(r.reason)) };
}
