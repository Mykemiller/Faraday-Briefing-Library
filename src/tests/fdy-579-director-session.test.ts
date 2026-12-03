// FDY-579 — Publish refused a real reviewer as "not on the reviewer list": the room had no Clerk browser
// client, so the 60-second session token went stale and the server action (a POST, which the middleware
// handshake cannot refresh) arrived signed out. The room now mounts <ClerkProvider>, and a signed-out
// click says "sign-in expired" rather than blaming the allow-list.
import { describe, it, expect } from "vitest";
import fs from "node:fs";
import path from "node:path";
import { createFixtureStore } from "@/lib/director/store";
import { directorConfig, publishBrief, submitFeedback } from "@/lib/director/service";
import { reasonText } from "@/lib/director/model";

const REVIEWER = "director@faraday.test";
const ID = "11111111-1111-4111-8111-111111111111";
const store = () => createFixtureStore({ reviewers: [REVIEWER], items: [] });
const ctx = (s: ReturnType<typeof store>, email: string | null) => ({ config: directorConfig({ DIRECTOR_ROOM: "1" }), verifiedEmail: email, store: s });

describe("FDY-579 · signed-out actions", () => {
  it("a click with no identity is 'signed_out', never 'not_authorized', and writes nothing", async () => {
    const s = store();
    expect(await publishBrief(ctx(s, null), ID, "PUBLISH")).toEqual({ ok: false, reason: "signed_out" });
    expect(await submitFeedback(ctx(s, null), ID, "fix it", "key-00000001")).toEqual({ ok: false, reason: "signed_out" });
    expect(s.writes).toEqual({ publishes: [], signoffs: [], feedback: [] });
  });
  it("a signed-in non-reviewer is still 'not_authorized'", async () => {
    expect(await publishBrief(ctx(store(), "someone@else.test"), ID, "PUBLISH")).toEqual({ ok: false, reason: "not_authorized" });
  });
  it("signed_out tells the reviewer to reload, not that they are off the list", () => {
    expect(reasonText("signed_out")).toMatch(/sign-in expired/i);
    expect(reasonText("signed_out")).not.toMatch(/reviewer list/i);
  });
});

describe("FDY-579 · the room mounts Clerk's browser client", () => {
  it("src/app/library/director/layout.tsx wraps every room page in <ClerkProvider>", () => {
    const code = fs.readFileSync(path.join(process.cwd(), "src/app/library/director/layout.tsx"), "utf8");
    expect(code).toMatch(/import \{ ClerkProvider \} from "@clerk\/nextjs"/);
    expect(code).toMatch(/<ClerkProvider>\{children\}<\/ClerkProvider>/);
  });
});
