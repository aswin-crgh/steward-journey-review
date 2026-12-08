// Student walk on the REAL UAT AI tutor (share link), in real time. Read-only on the CMS: it only plays.
// Usage: node walk.mjs <share-link> <out-dir> [--graph live.json] [--max-min 40] [--chip-wait 8] [--wrong wrong.json] [--idle idle.json] [--skip-to <beat>|quiz] [--video] [--slow 2]
// Needs Playwright: set RELAY_TOOLS_DIR to your relay tools folder (it holds mcp-review-edit with Playwright), or run from a folder with .tools/.
// Logs every line, screen, console error and failed request; drives each applet through its bridge, as the
// student would answer, tries one wrong answer where a step offers a choice, and flags anything that stalls.
import { createRequire } from 'node:module';
import { mkdirSync, appendFileSync, writeFileSync, readFileSync, existsSync, rmSync } from 'node:fs';
import { resolve } from 'node:path';
const TOOLS = resolve(process.env.RELAY_TOOLS_DIR || './.tools');
const require = createRequire(TOOLS + '/mcp-review-edit/package.json');
const { chromium } = require('playwright');
const [LINK, OUT] = process.argv.slice(2);
if (!LINK || !OUT) { console.error('usage: node walk.mjs <share-link> <out-dir> [options]'); process.exit(1); }
const arg = (k, d) => { const i = process.argv.indexOf(k); return i > 0 ? process.argv[i + 1] : d; };
const MAXMIN = +arg('--max-min', 45), STALL = +arg('--stall', 75), THINK = +arg('--think', 5) * 1000, TAP = +arg('--tap', 2.2) * 1000, EVERY = +arg('--every', 5) * 1000;
const mm = String(LINK).match(/share\/journey\/([0-9a-f-]{36})\/([^/?#]+)/);
if (!mm) { console.error('the first argument must be the journey share link'); process.exit(1); }
const id = mm[1], URLX = LINK.includes('lang=') ? LINK : LINK + (LINK.includes('?') ? '&' : '?') + 'lang=en';
mkdirSync(`${OUT}/frames`, { recursive: true });
const t0 = Date.now(), T = () => ((Date.now() - t0) / 1000).toFixed(0).padStart(5);
// timing pass: every child act starts a clock that the next new line stops (REPLY, and SLOW past --slow seconds)
const SLOWS = +(process.argv.includes('--slow') ? process.argv[process.argv.indexOf('--slow') + 1] : 2); let pendingAct = null;
const log = (k, m) => { const s = `${T()} ${k.padEnd(7)} ${m}`; appendFileSync(`${OUT}/walk.log`, s + '\n'); console.log(s);
  if (['DO', 'WRONG', 'PICK', 'TYPED'].includes(k) && !/E_BUSY|E_NO_TARGET|"ok":false/.test(m)) pendingAct = { t: Date.now(), what: `${k} ${String(m).slice(0, 60)}` }; };
const GRAPH = arg('--graph', `${OUT}/../pull/live.json`); const J0 = JSON.parse(readFileSync(GRAPH, 'utf8')); const J = J0.data || J0;
const beats = J.nodes.flatMap(n => n.subNodes.map(b => ({ ...b, node: n.nodeKey })));
const simOf = u => (String(u || '').match(/([0-9a-f]{8}-[0-9a-f-]{27})/) || [])[1];
const beatBySim = Object.fromEntries(beats.filter(b => b.type === 'mcpsim').map(b => [simOf(b.appletUrl), b]));

const browser = await chromium.launch({ args: ['--autoplay-policy=no-user-gesture-required', '--mute-audio'] });
// --video records the whole walk as webm in <out-dir>/video (motion, easing and reveal order, which stills cannot show)
const ctx = await browser.newContext({ viewport: { width: 1280, height: 800 }, ...(process.argv.includes('--video') ? { recordVideo: { dir: `${OUT}/video`, size: { width: 1280, height: 800 } } } : {}) });
const page = await ctx.newPage();
const netlog = m => appendFileSync(`${OUT}/net.log`, `${T()} ${m}\n`);
page.on('request', r => { const u = r.url(); if (r.method() !== 'GET' && !/analytics|sentry|posthog|clarity/.test(u)) netlog(`${r.method()} ${u.slice(0, 140)} ${String(r.postData() || '').slice(0, 400)}`); });
page.on('response', r => { const c = r.headers()['content-type'] || ''; if (/audio/.test(c)) netlog(`AUDIO ${r.status()} ${c} ${r.headers()['content-length'] || ''} ${r.url().slice(0, 120)}`); });
page.on('pageerror', e => log('PAGEERR', e.message.slice(0, 300)));
page.on('console', m => { if (m.type() === 'error') log('CONSOLE', m.text().slice(0, 300)); });
page.on('requestfailed', r => { if (!/analytics|sentry|posthog|clarity/.test(r.url())) log('REQFAIL', `${r.failure()?.errorText} ${r.url().slice(0, 160)}`); });
page.on('response', r => { if (r.status() >= 400 && !/analytics|sentry|posthog/.test(r.url())) log('HTTP', `${r.status()} ${r.url().slice(0, 160)}`); });

let shot = 0, lastSnap = 0, vis = new Set(); const lineCount = {};
const snap = async why => { lastSnap = Date.now(); const n = `${T().trim().padStart(4, '0')}s-${String(++shot).padStart(3, '0')}-${why.replace(/[^a-z0-9.-]+/gi, '_').slice(0, 50)}.png`; await page.screenshot({ path: `${OUT}/frames/${n}` }).catch(() => {}); log('SHOT', n); };
const lastMove = { t: Date.now() }; const moved = () => { lastMove.t = Date.now(); };

await page.goto(URLX, { waitUntil: 'domcontentloaded' });
await page.getByRole('button', { name: 'Start lesson' }).click({ timeout: 60000 });
log('START', J.title);
const seen = new Set(); let nextClicks = 0, lastSim = null, stallFlag = false, nextOfferedInApplet = new Set();
const CHROME = /^(Home|Pause lesson|Resume lesson|Mute sound|Unmute sound|Close tab|Open chat|Speak|Show chat|Hide chat|Previous step|Next step|Start lesson|Play|Pause|Back 10 seconds|Forward 10 seconds|Mute|Unmute|Playback speed|Full screen|Exit full screen|Collapse chat|Expand chat|Back to last step|Restart lesson|Back|Restart)$/;
const tries = {}, wrongDone = {};

const appletFrame = () => page.frames().find(f => /mcp-simulation\.content\.classrootsedu\.com\/view\//.test(f.url()));
const appletState = async f => f.evaluate(() => {
  const A = window.AppAPI; if (!A || !A.describePage) return { noapi: true };
  const d = A.describePage(), s = d.stateBySurface || {}, k = Object.keys(s)[0], x = s[k] || {};
  let life = null; try { life = A.state().lifecycle; } catch {}
  let exp = x.expected || null, q = null;
  try { const st = window.MiniShell?.spec?.steps?.find(y => y.id === x.currentStep); if (!exp && st?.expected) exp = st.expected();
    // journey-kit minis give the right move through auto(), not expected(): use it as the expected action
    if (!exp && st?.auto && (st.action || st.kind === 'chip')) { const a = st.auto() || {}; exp = { action: st.action || 'answerChip', args: a }; }
    if (st?.question) q = { correct: st.question.correct, options: st.question.options?.map(o => o.id || o) }; } catch {}
  return { surface: k, step: x.currentStep, life, exp, q, n: (x.expectedActions || []).length, acts: (x.expectedActions || []).map(a => a.action || a.name || a), bridge: Object.keys(window.__appletBridge || {}).slice(0, 30) };
}).catch(e => ({ err: e.message.slice(0, 120) }));

let lastStep = null; const SKIP = arg('--skip-to', null); let skipping = !!SKIP; const held = {};
const CMD = `${OUT}/cmd.txt`;
const runCmds = async () => {
  if (!existsSync(CMD)) return; const lines = readFileSync(CMD, 'utf8').split('\n').filter(Boolean); rmSync(CMD);
  for (const l of lines) { const [op, a, ...rest] = l.split(' '); const f = appletFrame();
    if (op === 'bridge') { const r = await f.evaluate(([x, y]) => { try { return JSON.stringify(window.__appletBridge[x](y, 'student') ?? null).slice(0, 240); } catch (e) { return 'THROW ' + e.message; } }, [a, JSON.parse(rest.join(' ') || 'null')]).catch(e => 'ERR ' + e.message.slice(0, 120)); log('CMD', `${l} -> ${r}`); }
    else if (op === 'tap') { await page.mouse.click(+a, +rest[0]); log('CMD', l); }
    else if (op === 'next') { await page.getByRole('button', { name: 'Next step' }).click({ timeout: 3000 }).catch(() => {}); log('CMD', l); }
    else if (op === 'chip') { const nm = [a, ...rest].join(' '); await page.getByRole('button', { name: nm, exact: true }).first().click({ timeout: 3000 }).catch(e => log('CMD', 'fail ' + e.message.slice(0, 100))); log('CMD', l); }
    else if (op === 'shot') { await snap(a || 'cmd'); }
    else if (op === 'text') { log('TEXT', await page.evaluate(() => document.body.innerText.slice(-600))); }
    else if (op === 'state') { const f2 = appletFrame(); log('FULL', JSON.stringify(await f2.evaluate(() => { const d = window.AppAPI.describePage(); return { s: d.stateBySurface, st: window.AppAPI.state() }; })).slice(0, 1800)); }
    else if (op === 'type') { const nm = [a, ...rest].join(' '); await page.getByPlaceholder('How can I help?').fill(nm).catch(e => log('CMD', 'fill fail ' + e.message.slice(0, 120))); await page.keyboard.press('Enter'); log('CMD', l); }
    else if (op === 'key') { await page.keyboard.type([a, ...rest].join(' '), { delay: 120 }); log('CMD', l); }
    else if (op === 'stop') { log('STOP', 'by command'); stopNow = true; }
    moved(); await page.waitForTimeout(700); } };
const WRONG = arg('--wrong', null) ? JSON.parse(readFileSync(arg('--wrong', null), 'utf8')) : {}, IDLE = arg('--idle', null) ? JSON.parse(readFileSync(arg('--idle', null), 'utf8')) : {}; const idleSince = {}, idleNoted = {}; let wrongPause = 0;
const typed = {}; let stopNow = false; let lastBtns = null, chipSig = null, chipT = 0, vanished = null, lastBeatText = null; const CHIPWAIT = +arg('--chip-wait', 40), quizTried = {}, quizWrong = {};
const quizItems = beats.filter(b => b.type === 'quiz').flatMap(b => (b.quizItems || []).map(q => ({ ...q, beat: b.key })));
while (!stopNow && Date.now() - t0 < MAXMIN * 60000) {
  await page.waitForTimeout(1000);
  await runCmds();
  if (skipping) { const f = appletFrame(); const b = f && beatBySim[simOf(f.url())]; const qItem = quizItems.find(q => q.beat === SKIP); const qOn = (SKIP === 'quiz' || qItem) && (!qItem || (await page.evaluate(() => document.body.innerText).catch(() => '')).includes(qItem.prompt)) && await page.getByText('Submit', { exact: true }).locator('visible=true').first().isVisible().catch(() => false); if ((b && b.key === SKIP) || qOn) { skipping = false; log('SKIP', 'reached ' + SKIP); } else { await page.getByRole('button', { name: 'Next step' }).click({ timeout: 1500 }).catch(() => {}); await page.waitForTimeout(1200); continue; } }
  // lines
  const text = await page.evaluate(() => document.body.innerText).catch(() => '');
  const nowLines = new Set(text.split('\n').map(s => s.trim()).filter(s => s.length > 3 && !/^\d+:\d+( \/ \d+:\d+)?$/.test(s)));
  let newLine = false;
  for (const l of nowLines) if (!vis.has(l)) { lineCount[l] = (lineCount[l] || 0) + 1; log('LINE', (lineCount[l] > 1 ? `[x${lineCount[l]}] ` : '') + l); moved(); newLine = true;
    if (pendingAct && !/^(TRY SAYING|Submit|Next|Check)/i.test(l)) { const d = (Date.now() - pendingAct.t) / 1000; log('REPLY', `${d.toFixed(1)}s after ${pendingAct.what}${d > SLOWS ? ' SLOW' : ''}`); pendingAct = null; } }
  for (const l of vis) if (!nowLines.has(l)) log('OFF', l.slice(0, 70));
  vis = nowLines;
  if (newLine) await snap('line'); else if (Date.now() - lastSnap > EVERY) await snap('tick');
  

  // the end screen changed: older builds say "Let's see where your journey continues", newer ones "Module Complete!" with a rewards panel; mid-journey recaps can also say "Module complete!", so only the rewards panel ends the walk
  if (/Let's see where your journey continues|YOUR REWARDS/.test(text)) { log('END', 'Module complete screen'); await snap('module-complete'); break; }

  // buttons the student can see
  const btns = await page.getByRole('button').evaluateAll(els => els.filter(e => { const r = e.getBoundingClientRect(); return r.width > 0 && r.height > 0; }).map(e => ({ name: (e.getAttribute('aria-label') || e.innerText || '').trim().replace(/\s+/g, ' '), dis: e.disabled }))).catch(() => []);
  const next = btns.find(b => b.name === 'Next step');
  const extra = btns.filter(b => b.name && !CHROME.test(b.name));
  const sigB = extra.map(b => b.name).join(' | '); if (sigB !== lastBtns) { lastBtns = sigB; log('BTNS', sigB || '(none)'); await snap('btns'); }

  const f = appletFrame();
  let st = null;
  if (f) {
    const sim = simOf(f.url());
    if (sim !== lastSim) { lastSim = sim; lastStep = null; const b = beatBySim[sim]; log('APPLET', `${b ? b.key : '?'} ${sim}`); await page.waitForTimeout(1500); await snap(`applet-${b ? b.key : sim.slice(0, 6)}-first`); moved(); }
    st = await appletState(f);
    const stepKey = `${lastSim}:${st.step}:${st.life}`;
    if (stepKey !== lastStep) { lastStep = stepKey; log('STATE', JSON.stringify(st).slice(0, 400)); moved(); await snap(`a-${beatBySim[lastSim]?.key || ''}-${st.step || st.life || 'x'}`); }
    if (st.err || st.noapi) { if (!seen.has('noapi' + lastSim)) { seen.add('noapi' + lastSim); log('NOTE', 'applet has no AppAPI: ' + (st.err || '')); } }
    if (next && !next.dis && st.life !== 'completed' && !nextOfferedInApplet.has(lastSim)) { nextOfferedInApplet.add(lastSim); log('NOTE', `Next arrow is live inside applet ${beatBySim[lastSim]?.key} before it is complete`); }
    // answer when the applet asks; only once its own speech has settled
    const quiet = Date.now() - lastMove.t > (tries[`${lastSim}:${st.step}`] ? TAP : THINK);
    if (quiet && st.life !== 'completed' && st.exp && st.exp.action) {
      const tk0 = `${lastSim}:${st.step}`;
      if (arg('--hold-step', null) === st.step) held[tk0] = true;
      const ea = st.exp.args || {};
      if (ea.op === 'check' && ea.num != null && ea.den != null && !typed[tk0]) {
        const boxes = f.locator('input:visible'), n = await boxes.count().catch(() => 0);
        if (n >= 2) {
          typed[tk0] = true;
          await boxes.nth(0).click({ timeout: 2500 }).catch(() => {}); await page.keyboard.type(String(ea.num), { delay: 150 });
          await boxes.nth(1).click({ timeout: 2500 }).catch(() => {}); await page.keyboard.type(String(ea.den), { delay: 150 });
          await f.getByText('Check', { exact: true }).first().click({ timeout: 2500 }).catch(e => log('NOTE', 'check click ' + e.message.slice(0, 100)));
          log('TYPED', `${ea.num}/${ea.den} into the real boxes at ${beatBySim[lastSim]?.key} ${st.step}`); moved(); continue;
        }
      }
      const k0 = `${beatBySim[lastSim]?.key}:${st.step}`; idleSince[tk0] = idleSince[tk0] || Date.now();
      if (IDLE[k0] && Date.now() - idleSince[tk0] < IDLE[k0] * 1000) { if (!idleNoted[tk0]) { idleNoted[tk0] = true; log('IDLE', `holding ${k0} untouched for ${IDLE[k0]}s`); } moved(); continue; }
      if (WRONG[k0] && WRONG[k0].length) { const w = WRONG[k0].shift(); const r = await f.evaluate(([a, x]) => { try { return JSON.stringify(window.__appletBridge[a](x, 'student') ?? null).slice(0, 200); } catch (e) { return 'THROW ' + e.message; } }, [w.action, w.args]).catch(e => 'ERR ' + e.message.slice(0, 120)); log('WRONG', `${k0} ${w.action} ${JSON.stringify(w.args)} -> ${r}`); await page.waitForTimeout(700); await snap(`wrong-${k0}`); moved(); wrongPause = Date.now(); continue; }
      if (wrongPause && Date.now() - wrongPause < 9000) continue;
      const tk = `${lastSim}:${st.step}`; if (!held[tk]) tries[tk] = (tries[tk] || 0) + 1;
      if (held[tk]) { /* waits for cmd.txt */ } else if (tries[tk] <= 20) {
        const r = await f.evaluate(([a, x]) => { try { const v = window.__appletBridge[a](x, 'student'); return JSON.stringify(v ?? null).slice(0, 200); } catch (e) { return 'THROW ' + e.message; } }, [st.exp.action, st.exp.args]).catch(e => 'ERR ' + e.message.slice(0, 120));
        if (/E_NO_TARGET/.test(r)) tries[tk]--; else { log('DO', `${st.exp.action} ${JSON.stringify(st.exp.args).slice(0, 120)} -> ${r}`); moved(); }
        if (/"correct":false/.test(r)) { held[tk] = true; log('HOLD', `wrong by the applet at ${beatBySim[lastSim]?.key} ${st.step}; waiting for a command`); await snap('hold'); }
      } else if (tries[tk] === 21) { log('BLOCK?', `applet ${beatBySim[lastSim]?.key} step ${st.step}: expected action applied 20 times and the step did not move`); await snap('stuck-step'); }
    }
  }
  // video state
  const v = await page.evaluate(() => { const v = document.querySelector('video'); return v ? { t: +v.currentTime.toFixed(1), d: +(v.duration || 0).toFixed(1), p: v.paused, e: v.ended, err: v.error?.message || null, rs: v.readyState, src: (v.currentSrc || '').slice(-60) } : null; }).catch(() => null);
  if (v) {
    if (!seen.has('v' + v.src)) { seen.add('v' + v.src); log('VIDEO', JSON.stringify(v)); await snap('video'); }
    if (v.err) log('BLOCK?', 'video error ' + v.err);
    if (!v.p && !v.e) moved();
    if (v.p && !v.e && v.t === 0 && Date.now() - lastMove.t > 6000) { await page.evaluate(() => document.querySelector('video').play().catch(() => {})); log('NOTE', 'video sat paused at 0; pressed play'); moved(); }
  }
  // quiz in the host: the first item of each quiz is answered wrong on purpose
  const quizUp = await page.getByText('Submit', { exact: true }).locator('visible=true').first().isVisible().catch(() => false);
  const afterQuiz = await page.getByText('Finish Quiz', { exact: true }).isVisible().catch(() => false);
  if (quizUp && !globalThis.__qT) globalThis.__qT = Date.now();
  if (!quizUp) globalThis.__qT = 0;
  if (quizUp && Date.now() - globalThis.__qT < THINK) { await page.waitForTimeout(500); continue; }
  if (quizUp) {
    const item = quizItems.find(q => text.includes(q.prompt));
    if (!item) { if (!seen.has('qnone')) { seen.add('qnone'); log('BLOCK?', 'quiz on screen with no matching item'); await snap('quiz-unknown'); } }
    else if (!quizTried[item.id]) {
      quizTried[item.id] = true; await snap('quiz-' + item.id);
      const right = (item.answerKey || [])[0] ?? 0, n = (item.options || []).length, wrong = !quizWrong[item.beat] && n > 1;
      const pick = wrong ? (right + 1) % n : right; if (wrong) quizWrong[item.beat] = true;
      if (item.type !== 'mcq') log('NOTE', 'quiz item type ' + item.type);
      const o = page.getByRole('button', { name: `${'ABCDEF'[pick]} ${item.options?.[pick]}` }).locator('visible=true').first();
      await o.click({ timeout: 4000 }).catch(e => log('BLOCK?', 'quiz option not clickable: ' + e.message.slice(0, 120)));
      await page.waitForTimeout(600); await page.getByText('Submit', { exact: true }).locator('visible=true').first().click({ timeout: 3000 }).catch(e => log('BLOCK?', 'submit: ' + e.message.slice(0, 120)));
      log('QUIZ', `${item.id} chose "${item.options?.[pick]}" ${wrong ? '(wrong on purpose)' : '(right)'}`); moved(); globalThis.__qT = Date.now(); await page.waitForTimeout(2500); await snap('quiz-after-' + item.id);
    }
    continue;
  }
  const qNext = await page.getByText('Next', { exact: true }).locator('visible=true').first().isVisible().catch(() => false);
  if ((afterQuiz || qNext) && !globalThis.__nT) globalThis.__nT = Date.now(); if (!(afterQuiz || qNext)) globalThis.__nT = 0;
  if ((afterQuiz || qNext) && Date.now() - globalThis.__nT < 6000) { await page.waitForTimeout(500); continue; }
  if ((afterQuiz || qNext)) { globalThis.__nT = 0; await page.getByText(afterQuiz ? 'Finish Quiz' : 'Next', { exact: true }).locator('visible=true').first().click({ timeout: 3000 }).catch(() => {}); log('QUIZ', afterQuiz ? 'finish' : 'next'); moved(); continue; }
  // chips: left untapped for CHIPWAIT seconds to see whether they stay; if they go, the chat is the way through
  const sig = extra.map(b => b.name).join(' | ');
  if (extra.length) {
    if (chipSig !== sig) { chipSig = sig; chipT = Date.now(); log('CHIPS', sig); await snap('chips'); }
    if (Date.now() - chipT > CHIPWAIT * 1000) {
      const pick = extra.find(b => !b.dis);
      if (pick) { await page.getByRole('button', { name: pick.name, exact: true }).first().click({ timeout: 3000 }).catch(e => log('NOTE', 'click failed ' + e.message.slice(0, 100))); log('PICK', `${pick.name} (buttons stayed ${CHIPWAIT}s)`); chipSig = null; moved(); await page.waitForTimeout(1500); continue; }
    }
    moved();
  } else if (chipSig) {
    const held = ((Date.now() - chipT) / 1000).toFixed(0), same = lastBeatText === text.split('\n').slice(-1)[0];
    log('VANISH', `buttons [${chipSig}] left after ${held}s with no tap; applet=${st ? st.step + '/' + st.life : 'none'}`); await snap('chips-gone');
    vanished = { sig: chipSig, t: Date.now(), step: st ? st.step : null, sim: lastSim }; chipSig = null;
  }
  if (vanished && Date.now() - vanished.t > 45000) {
    const same = st && st.step === vanished.step && lastSim === vanished.sim && st.life !== 'completed';
    if (same) { log('BLOCK?', `still on ${st.step} 45s after buttons [${vanished.sig}] left, none back`); await snap('chips-still-gone'); await page.getByRole('button', { name: 'Open chat' }).click({ timeout: 3000 }).catch(() => {}); await page.waitForTimeout(1200); const first = vanished.sig.split(' | ')[0]; await page.getByPlaceholder('How can I help?').fill(first).catch(() => {}); await page.keyboard.press('Enter'); log('TYPE', first); }
    vanished = null; moved();
  }
  // arrow: only when nothing is happening
  const quietLong = Date.now() - lastMove.t > 9000;
  if (next && !next.dis && quietLong && (!st || st.life === 'completed' || st.noapi || st.err)) {
    await page.getByRole('button', { name: 'Next step' }).click({ timeout: 3000 }).catch(() => {}); nextClicks++; log('NEXT', `arrow #${nextClicks}`); moved();
    await page.waitForTimeout(800); await snap(`after-next-${nextClicks}`);
  }
  if (Date.now() - lastMove.t > STALL * 1000 && !stallFlag) { stallFlag = true; log('BLOCK?', `nothing moved for ${STALL}s; next=${JSON.stringify(next)} extra=${JSON.stringify(extra)} applet=${JSON.stringify(st).slice(0, 300)}`); await snap('stall'); writeFileSync(`${OUT}/stall-${shot}.txt`, text); }
  if (Date.now() - lastMove.t > 240 * 1000) { log('STOP', 'stalled 4 minutes; ending walk here'); break; }
  if (Date.now() - lastMove.t < 5000) stallFlag = false;
}
await snap('last');
writeFileSync(`${OUT}/transcript.txt`, await page.evaluate(() => document.body.innerText).catch(() => ''));
await browser.close();
log('DONE', 'walk finished');
