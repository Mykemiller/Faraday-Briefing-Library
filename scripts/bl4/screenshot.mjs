#!/usr/bin/env node
// BL4-03 (FDY-571) — screenshot a rendered briefing's cover and each figure with headless Chrome.
//
//   node scripts/bl4/screenshot.mjs <briefing.html> <out-dir> [--width 1100] [--chrome <path>]
//
// Drives Chrome over the DevTools protocol (Node's built-in WebSocket; no puppeteer). Waits for the
// entry motion to finish, then writes cover.png and fig-<n>-<type>.png. Local files only.

import { spawn } from "node:child_process";
import { mkdirSync, writeFileSync, mkdtempSync } from "node:fs";
import { tmpdir } from "node:os";
import { join, resolve } from "node:path";
import { pathToFileURL, fileURLToPath } from "node:url";

const DEFAULT_CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome";
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

export async function screenshotBriefing(htmlPath, outDir, { width = 1100, chrome = process.env.CHROME_PATH || DEFAULT_CHROME } = {}) {
  mkdirSync(outDir, { recursive: true });
  const port = 9300 + Math.floor(Math.random() * 500);
  const profile = mkdtempSync(join(tmpdir(), "bl4-shot-"));
  const proc = spawn(chrome, ["--headless=new", "--disable-gpu", "--hide-scrollbars", `--remote-debugging-port=${port}`,
    `--user-data-dir=${profile}`, `--window-size=${width},900`, "about:blank"], { stdio: "ignore" });
  try {
    let target;
    for (let i = 0; i < 50 && !target; i++) {
      try { const list = await (await fetch(`http://127.0.0.1:${port}/json`)).json(); target = list.find((t) => t.type === "page"); } catch { /* not up yet */ }
      if (!target) await sleep(200);
    }
    if (!target) throw new Error("Chrome did not start");
    const ws = new WebSocket(target.webSocketDebuggerUrl);
    await new Promise((r, j) => { ws.onopen = r; ws.onerror = j; });
    let id = 0;
    const pending = new Map();
    ws.onmessage = (m) => { const d = JSON.parse(m.data); if (d.id && pending.has(d.id)) { pending.get(d.id)(d); pending.delete(d.id); } };
    const send = (method, params = {}) => new Promise((r) => { const k = ++id; pending.set(k, r); ws.send(JSON.stringify({ id: k, method, params })); });
    const evaluate = async (expr) => (await send("Runtime.evaluate", { expression: expr, returnByValue: true, awaitPromise: true })).result?.result?.value;
    await send("Page.enable");
    await send("Emulation.setDeviceMetricsOverride", { width, height: 900, deviceScaleFactor: 1, mobile: false });
    await send("Page.navigate", { url: pathToFileURL(resolve(htmlPath)).href });
    await sleep(2500);
    const shots = [];
    const cover = await evaluate(`(()=>{const r=document.querySelector('.cover').getBoundingClientRect();return {x:0,y:r.top+scrollY,w:innerWidth,h:Math.min(r.height,1400)}})()`);
    const capture = async (clip, file) => {
      const r = await send("Page.captureScreenshot", { format: "png", captureBeyondViewport: true, clip: { x: clip.x, y: clip.y, width: clip.w, height: clip.h, scale: 1 } });
      writeFileSync(join(outDir, file), Buffer.from(r.result.data, "base64"));
      shots.push(file);
    };
    await capture(cover, "cover.png");
    const figs = await evaluate(`[...document.querySelectorAll('figure[data-fig-index]')].map((f,k)=>({k:k+1,type:f.dataset.figType}))`);
    for (const f of figs) {
      await evaluate(`document.querySelectorAll('figure[data-fig-index]')[${f.k - 1}].scrollIntoView({block:'start'})`);
      await sleep(f.type === "signal_velocity" ? 4200 : f.type === "agreements_timeline" ? 3500 : 2200);
      const box = await evaluate(`(()=>{const r=document.querySelectorAll('figure[data-fig-index]')[${f.k - 1}].getBoundingClientRect();return {x:r.left,y:r.top+scrollY,w:r.width,h:r.height}})()`);
      await capture(box, `fig-${f.k}-${f.type}.png`);
    }
    ws.close();
    return shots;
  } finally {
    proc.kill();
  }
}

if (process.argv[1] && resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  const [html, out, ...rest] = process.argv.slice(2);
  if (!html || !out) { console.error("usage: node scripts/bl4/screenshot.mjs <briefing.html> <out-dir> [--width 1100] [--chrome <path>]"); process.exit(2); }
  const opt = {};
  for (let i = 0; i < rest.length; i++) { if (rest[i] === "--width") opt.width = +rest[++i]; if (rest[i] === "--chrome") opt.chrome = rest[++i]; }
  screenshotBriefing(html, out, opt).then((s) => console.log(`wrote ${s.length} screenshots to ${out}: ${s.join(", ")}`)).catch((e) => { console.error(e.message); process.exit(1); });
}
