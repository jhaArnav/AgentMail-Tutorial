// Render the guide to PDF with real "Page X of Y" numbers via Chrome DevTools Protocol.
// Node 24 has global fetch + WebSocket, so no external deps.
const { spawn } = require('child_process');
const fs = require('fs');

const CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome";
const URL = "file:///Users/arnavjha/Downloads/LMC3403/index.html";
const OUT = "/Users/arnavjha/Downloads/LMC3403/AI-Email-Agent-Guide.pdf";
const PORT = 9412;
const sleep = ms => new Promise(r => setTimeout(r, ms));

const chrome = spawn(CHROME, [
  "--headless=new", "--disable-gpu", `--remote-debugging-port=${PORT}`,
  "--no-first-run", "--no-default-browser-check", "about:blank"
], { stdio: 'ignore' });

(async () => {
  let ver;
  for (let i = 0; i < 60; i++) {
    try { ver = await (await fetch(`http://127.0.0.1:${PORT}/json/version`)).json(); break; }
    catch (e) { await sleep(150); }
  }
  if (!ver) throw new Error("devtools not reachable");

  const ws = new WebSocket(ver.webSocketDebuggerUrl);
  await new Promise((res, rej) => { ws.onopen = res; ws.onerror = rej; });

  let id = 0; const pend = new Map();
  ws.onmessage = ev => {
    const m = JSON.parse(ev.data);
    if (m.id && pend.has(m.id)) { pend.get(m.id)(m.result); pend.delete(m.id); }
  };
  const send = (method, params = {}, sessionId) => new Promise(res => {
    const _id = ++id; pend.set(_id, res);
    ws.send(JSON.stringify({ id: _id, method, params, ...(sessionId ? { sessionId } : {}) }));
  });

  const { targetId } = await send("Target.createTarget", { url: "about:blank" });
  const { sessionId } = await send("Target.attachToTarget", { targetId, flatten: true });
  await send("Page.enable", {}, sessionId);
  await send("Page.navigate", { url: URL }, sessionId);
  await sleep(2200);

  const footer = `<div style="width:100%;font-size:8px;color:#8a8aa2;text-align:center;font-family:-apple-system,Arial,sans-serif;padding-top:1px;">Page <span class="pageNumber"></span> of <span class="totalPages"></span></div>`;
  const { data } = await send("Page.printToPDF", {
    printBackground: true,
    displayHeaderFooter: true,
    headerTemplate: "<div></div>",
    footerTemplate: footer,
    preferCSSPageSize: true
  }, sessionId);

  fs.writeFileSync(OUT, Buffer.from(data, 'base64'));
  console.log("PDF written:", OUT);
  ws.close(); chrome.kill(); process.exit(0);
})().catch(e => { console.error("ERROR:", e.message); chrome.kill(); process.exit(1); });
