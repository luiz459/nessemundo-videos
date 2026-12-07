import * as THREE from 'three';
import { drawChar } from './chars2.js';
import { buildEnv } from './envs2.js';
const W = 1080, H = 1920;
function mk(id, alpha) { const r = new THREE.WebGLRenderer({ canvas: document.getElementById(id), antialias: true, alpha, preserveDrawingBuffer: true }); r.setPixelRatio(1); r.setSize(W, H, false); r.toneMapping = THREE.ACESFilmicToneMapping; r.toneMappingExposure = 1.08; r.outputColorSpace = THREE.SRGBColorSpace; return r; }
const rb = mk('bg', false); rb.shadowMap.enabled = true; rb.shadowMap.type = THREE.PCFSoftShadowMap;
const rf = mk('fg', true); rf.toneMapping = THREE.NoToneMapping; rf.setClearColor(0x000000, 0);
const cam = new THREE.PerspectiveCamera(40, W / H, 0.1, 400);
let sb, sf, env, cur = null, actors = {}, props = {};
const L = (a, b, k) => a + (b - a) * k, V = (a, b, k) => a.map((v, i) => L(v, b[i], k));
const EASE = { out: u => 1 - Math.pow(1 - u, 2.4), io: u => 0.5 - 0.5 * Math.cos(Math.PI * u), lin: u => u };
function ensure(name) { if (cur === name) return; cur = name; sb = new THREE.Scene(); env = buildEnv(name); sb.add(env.group); sb.background = env.bg; sb.fog = env.fog; sf = new THREE.Scene(); actors = {}; props = {}; }
function plane(w, h, cw, ch) { const c = document.createElement('canvas'); c.width = cw; c.height = ch; const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ map: t, transparent: true, alphaTest: 0.03, side: THREE.DoubleSide })); return { c, ctx: c.getContext('2d'), t, m }; }
function signDraw(g, lines, w, h) { g.clearRect(0, 0, w, h); const post = (x) => { g.fillStyle = '#7a4a26'; g.fillRect(x - 22, h * 0.55, 44, h * 0.45); g.lineWidth = 12; g.strokeStyle = '#141010'; g.strokeRect(x - 22, h * 0.55, 44, h * 0.45); }; post(w * 0.28); post(w * 0.72);
  const bx = 30, by = 30, bw = w - 60, bh = h * 0.6; g.fillStyle = '#d9a35a'; g.beginPath(); g.roundRect(bx, by, bw, bh, 26); g.fill(); g.save(); g.clip(); for (let k = 0; k < 5; k++) { g.fillStyle = k % 2 ? 'rgba(120,60,20,.12)' : 'rgba(255,240,200,.1)'; g.fillRect(bx, by + k * bh / 5, bw, bh / 5); g.fillStyle = 'rgba(80,40,10,.45)'; g.fillRect(bx, by + k * bh / 5, bw, 5); } g.restore(); g.lineWidth = 14; g.strokeStyle = '#141010'; g.beginPath(); g.roundRect(bx, by, bw, bh, 26); g.stroke();
  g.textAlign = 'center'; g.textBaseline = 'middle'; const fs = Math.min(150, bh / lines.length * 0.78); g.font = `900 ${fs}px Poppins, Arial Black, sans-serif`; lines.forEach((s, i) => { const y = by + bh * (i + 0.5) / lines.length + 6; g.fillStyle = i === 0 ? '#c41e1e' : '#2a1a10'; g.fillText(s, w / 2, y, bw - 50); }); }
function getActor(a) {
  if (actors[a.id]) return actors[a.id]; const hgt = 3.6 * (a.ch.scale || 1); const p = plane(hgt * 0.75, hgt, 768, 1024); p.m.renderOrder = 2; sf.add(p.m);
  const sh = new THREE.Mesh(new THREE.CircleGeometry(0.6, 32), new THREE.MeshBasicMaterial({ color: 0, transparent: true, opacity: 0.36, depthWrite: false })); sh.rotation.x = -Math.PI / 2; sb.add(sh);
  return actors[a.id] = { ...p, hgt, sh };
}
function tableDraw(g, w, h, n) { g.clearRect(0, 0, w, h); const K = '#141010'; const ty = h * 0.34;
  g.fillStyle = '#7a4a26'; for (const x of [w * 0.1, w * 0.86]) { g.fillRect(x, ty + 60, 40, h - ty - 70); g.lineWidth = 10; g.strokeStyle = K; g.strokeRect(x, ty + 60, 40, h - ty - 70); }
  g.fillStyle = '#a8683a'; g.beginPath(); g.roundRect(20, ty, w - 40, 110, 22); g.fill(); g.lineWidth = 12; g.strokeStyle = K; g.stroke(); g.fillStyle = 'rgba(255,230,190,.25)'; g.fillRect(34, ty + 12, w - 68, 18);
  const pw = Math.min(200, (w - 120) / Math.max(n, 1) - 20); for (let i = 0; i < n; i++) { const x = w / 2 + (i - (n - 1) / 2) * (pw + 24), y = ty + 6; g.fillStyle = '#fffaf0'; g.beginPath(); g.ellipse(x, y, pw / 2, pw * 0.2, 0, 0, 7); g.fill(); g.lineWidth = 8; g.strokeStyle = K; g.stroke();
    g.fillStyle = '#f2f0e0'; g.beginPath(); g.ellipse(x - pw * 0.12, y - pw * 0.08, pw * 0.2, pw * 0.11, 0, 0, 7); g.fill(); g.fillStyle = '#6a3a1e'; g.beginPath(); g.ellipse(x + pw * 0.14, y - pw * 0.07, pw * 0.17, pw * 0.1, 0, 0, 7); g.fill(); g.fillStyle = '#e8503a'; g.beginPath(); g.arc(x - pw * 0.02, y - pw * 0.13, pw * 0.07, 0, 7); g.fill(); g.fillStyle = '#5aa83a'; g.beginPath(); g.arc(x + pw * 0.3, y - pw * 0.12, pw * 0.06, 0, 7); g.fill(); } }
function bedDraw(g, w, h) { const K = '#141010'; g.clearRect(0, 0, w, h); g.lineWidth = 12; g.strokeStyle = K;
  g.fillStyle = '#8a5a34'; g.beginPath(); g.roundRect(14, h * 0.18, 70, h * 0.8, 16); g.fill(); g.stroke(); g.beginPath(); g.roundRect(w - 84, h * 0.4, 70, h * 0.58, 16); g.fill(); g.stroke();
  g.fillStyle = '#a06a40'; g.beginPath(); g.roundRect(40, h * 0.62, w - 80, h * 0.2, 14); g.fill(); g.stroke();
  g.fillStyle = '#fffaf0'; g.beginPath(); g.ellipse(230, h * 0.44, 150, 70, -0.1, 0, 7); g.fill(); g.stroke();
  g.fillStyle = '#5a8ae0'; g.beginPath(); g.moveTo(330, h * 0.36); g.quadraticCurveTo(w * 0.62, h * 0.22, w - 100, h * 0.4); g.lineTo(w - 70, h * 0.66); g.lineTo(300, h * 0.66); g.closePath(); g.fill(); g.stroke();
  g.strokeStyle = 'rgba(255,255,255,.5)'; g.lineWidth = 8; for (let k = 0; k < 5; k++) { const x = 420 + k * (w - 560) / 4; g.beginPath(); g.moveTo(x, h * 0.34); g.lineTo(x - 20, h * 0.64); g.stroke(); } }
function deskDraw(g, w, h) { const K = '#141010'; g.clearRect(0, 0, w, h); g.lineWidth = 12; g.strokeStyle = K; const ty = h * 0.5;
  g.fillStyle = '#2a2a30'; g.beginPath(); g.roundRect(w * 0.64, h * 0.12, w * 0.3, h * 0.28, 14); g.fill(); g.stroke(); g.fillStyle = '#7ab8f0'; g.fillRect(w * 0.66, h * 0.15, w * 0.26, h * 0.21); g.fillStyle = '#fff'; for (let k = 0; k < 3; k++) g.fillRect(w * 0.68, h * (0.18 + k * 0.055), w * (0.14 + (k % 2) * 0.06), h * 0.025);
  g.fillStyle = '#555'; g.fillRect(w * 0.77, h * 0.4, w * 0.04, ty - h * 0.4); g.strokeRect(w * 0.77, h * 0.4, w * 0.04, ty - h * 0.4);
  g.fillStyle = '#f2efe8'; g.beginPath(); g.roundRect(20, ty, w - 40, 70, 14); g.fill(); g.stroke(); g.fillStyle = '#c8c8d0'; for (const x of [w * 0.12, w * 0.86]) { g.fillRect(x, ty + 70, 34, h - ty - 76); g.strokeRect(x, ty + 70, 34, h - ty - 76); }
  g.fillStyle = '#ddd'; g.beginPath(); g.roundRect(w * 0.36, ty - 18, w * 0.28, 22, 6); g.fill(); g.lineWidth = 6; g.stroke(); g.fillStyle = '#fff'; g.beginPath(); g.roundRect(w * 0.76, ty - 60, 50, 60, 8); g.fill(); g.stroke(); }
function getProp(pr) { if (props[pr.id]) return props[pr.id]; let p;
  if (pr.kind === 'bed' || pr.kind === 'desk') { p = plane(pr.w, pr.h, 1400, Math.round(1400 * pr.h / pr.w)); (pr.kind === 'bed' ? bedDraw : deskDraw)(p.ctx, p.c.width, p.c.height); p.t.needsUpdate = true; p.m.renderOrder = 3; sf.add(p.m); }
  if (pr.kind === 'table') { p = plane(pr.w, pr.h, 1400, Math.round(1400 * pr.h / pr.w)); p.n = -1; p.m.renderOrder = 3; sf.add(p.m); } if (pr.kind === 'sign') { p = plane(pr.w, pr.h, 1024, Math.round(1024 * pr.h / pr.w)); signDraw(p.ctx, pr.lines, p.c.width, p.c.height); p.t.needsUpdate = true; sf.add(p.m); } return props[pr.id] = p; }
window.setupShot = sp => { ensure(sp.env); for (const k in actors) { sf.remove(actors[k].m); sb.remove(actors[k].sh); } for (const k in props) sf.remove(props[k].m); actors = {}; props = {}; };
const HEART = '<svg viewBox="0 0 100 90" width="W" height="W"><path d="M50 86 C10 58 0 38 8 22 C18 2 42 4 50 22 C58 4 82 2 92 22 C100 38 90 58 50 86Z" fill="#ff4d6d" stroke="#141010" stroke-width="7" stroke-linejoin="round"/><ellipse cx="30" cy="28" rx="9" ry="6" fill="#fff" opacity=".7"/></svg>';
window.frame = (t, sp) => {
  const u = Math.min(1, t / sp.dur), e = EASE[sp.ease || 'out'](u), c = sp.cam;
  const cp = V(c.p0, c.p1 || c.p0, e), ct = V(c.t0, c.t1 || c.t0, e); let fov = L(c.f0 || 38, c.f1 || c.f0 || 38, e);
  let sx = 0.025 * Math.sin(t * 6.1 + 1) + 0.012 * Math.sin(t * 15.3), sy = 0.02 * Math.sin(t * 5.3) + 0.01 * Math.sin(t * 13.1);
  for (const p of sp.shake || []) { const d = t - p; if (d >= 0 && d < 0.5) { sx += 0.22 * Math.exp(-d * 10) * Math.sin(d * 75); sy += 0.16 * Math.exp(-d * 10) * Math.cos(d * 66); } }
  for (const p of sp.punch || []) { const d = t - p; if (d >= 0 && d < 0.45) fov /= 1 + 0.16 * Math.exp(-d * 12); }
  cam.position.set(cp[0] + sx, cp[1] + sy, cp[2]); cam.lookAt(ct[0] + sx * 0.6, ct[1] + sy * 0.6, ct[2]); cam.fov = fov; cam.updateProjectionMatrix();
  for (const a of sp.actors || []) {
    const A = getActor(a), st = { t: t + (a.ph || 0), ...a.s }; let x = a.at[0], z = a.at[1];
    if (a.to) { const k = EASE.io(Math.min(1, Math.max(0, (t - (a.t0 || 0)) / ((a.t1 || sp.dur) - (a.t0 || 0))))); x = L(a.at[0], a.to[0], k); z = L(a.at[1], a.to[1], k); if (k > 0 && k < 1) st.walk = t * 9; }
    const bt = (t * 0.8 + (a.ph || 0)) % 3.4; st.blink = bt < 0.14 ? 1 : 0;
    if (a.talk) st.talk = a.talk.some(([p, q]) => t >= p && t < q);
    drawChar(A.ctx, a.ch, st); A.t.needsUpdate = true; A.m.material.color.set(sp.tint || '#ffffff');
    let sc = 1; if (a.pop != null) { const d = (t - a.pop) / 0.28; sc = d < 0 ? 0.001 : d < 1 ? Math.max(0.001, 1 + 0.18 * Math.sin(d * Math.PI) - (1 - d) * (1 - d) * 0.0) * Math.min(1, d * 1.6) : 1; }
    const yoff = A.hgt / 2 - 0.028 * A.hgt; A.m.position.set(x, yoff * sc, z); A.m.rotation.y = Math.atan2(cam.position.x - x, cam.position.z - z); A.m.scale.set((a.flip ? -1 : 1) * sc, sc, 1); A.m.rotation.z = a.roll || 0; if (a.y != null) A.m.position.y = a.y; A.sh.visible = !a.roll;
    A.sh.position.set(x + 0.18, 0.02, z - 0.05); A.sh.scale.set(1.5 * (a.ch.scale || 1) * sc, 0.6 * (a.ch.scale || 1) * sc, 1);
  }
  for (const pr of sp.props || []) { const P = getProp(pr); if (pr.kind === 'table') { const n = pr.plates + (pr.addAt != null && t >= pr.addAt ? 1 : 0); if (n !== P.n) { tableDraw(P.ctx, P.c.width, P.c.height, n); P.t.needsUpdate = true; P.n = n; } } let y = pr.at[1]; if (pr.drop != null) { const d = Math.max(0, t - pr.drop); const k = Math.min(1, d / 0.22); y = pr.at[1] + (1 - k * k) * 4; if (k >= 1) y = pr.at[1] + Math.abs(Math.sin((d - 0.22) * 18)) * 0.25 * Math.exp(-(d - 0.22) * 8); } P.m.position.set(pr.at[0], y + pr.h / 2, pr.at[2]); P.m.rotation.y = (pr.kind === 'bed' || pr.kind === 'desk' || pr.kind === 'table') ? 0 : Math.atan2(cam.position.x - pr.at[0], cam.position.z - pr.at[2]) * 0.6; }
  if (env.sunFix) { env.sun.position.set(...env.sunFix); env.sun.target.position.set(0, 0, -2); } else if (env.sun) { env.sun.target.position.set(cp[0], 0, cp[2] - 8); env.sun.position.set(cp[0] - 10, env.sunLow ? 6 : 16, cp[2] + (env.sunLow ? -14 : 1)); }
  env.fx && env.fx(t);
  rb.render(sb, cam); rf.render(sf, cam);
  const blur = sp.dof ?? 4; document.getElementById('bg').style.filter = `blur(${blur}px) saturate(1.1)`;
  // whip transition
  const wrap = document.getElementById('wrap'); let wf = 'none', tx = 0;
  if (sp.tr === 'whip' && t < 0.2) { const k = 1 - t / 0.2; wf = `url(#mb${Math.round(k * 6)})`; tx = k * 260; }
  if (sp.trOut === 'whip' && sp.dur - t < 0.12) { const k = 1 - (sp.dur - t) / 0.12; wf = `url(#mb${Math.round(k * 6)})`; tx = -k * 260; }
  wrap.style.filter = wf; wrap.style.transform = `translateX(${tx}px) scale(${1 + Math.abs(tx) / 1200})`;
  let html = '';
  for (const o of sp.ov || []) { if (t < o.t0 || (o.t1 != null && t >= o.t1)) continue; const d = (t - o.t0) / 0.3, s = d < 1 ? (1.25 - 0.25 * d) * Math.min(1, d * 2.2) : 1;
    if (o.kind === 'hearts') { for (let i = 0; i < 6; i++) { const tt = t - o.t0 - i * 0.18; if (tt < 0) continue; const x = 300 + ((i * 197) % 480), y = 1000 - tt * 260, w = 90 + (i % 3) * 30; html += `<div style="position:absolute;left:${x}px;top:${y}px;opacity:${Math.max(0, 1 - tt / 2.2)};transform:translate(-50%,-50%) scale(${Math.min(1, tt * 4)}) rotate(${Math.sin(tt * 3 + i) * 14}deg)">${HEART.replaceAll('W', w)}</div>`; } continue; }
    if (o.kind === 'phone') { const ring = o.state === 'ring' ? Math.sin(t * 50) * 7 : 0; const sc2 = s * (o.scale || 1);
      let body = `<div style="font-size:150px;font-weight:800;color:#fff;letter-spacing:-4px">${o.time || '06:00'}</div><div style="font-size:42px;color:#cde;margin-top:-10px">${o.label || 'ALARME'}</div>`;
      if (o.state === 'ring') body += `<div style="margin-top:60px;font-size:120px">🔔</div><div style="display:flex;gap:24px;justify-content:center;margin-top:50px"><div class="pbtn" style="background:#8a8a96;${o.noSnooze ? 'text-decoration:line-through;opacity:.5' : ''}">SONECA</div><div class="pbtn" style="background:#e8342e">PARAR</div></div>`;
      if (o.state === 'x') body += `<div style="margin-top:70px;display:flex;justify-content:center"><div class="pbtn" style="background:#8a8a96;position:relative">SONECA<div style="position:absolute;inset:-30px;display:flex;align-items:center;justify-content:center;font-size:200px;color:#e8342e;font-weight:900">✕</div></div></div>`;
      if (o.state === 'ok') body += `<div style="margin-top:70px;font-size:170px;color:#3ad86a;font-weight:900">✓</div><div style="font-size:48px;color:#fff;font-weight:800">DESLIGADO</div>`;
      if (o.state === 'custom') body = o.body;
      if (o.state === 'list') { body = `<div style="font-size:52px;color:#fff;font-weight:800;margin:10px 0 20px">ALARMES</div>`; for (let k = 0; k < 10; k++) { const on = t - o.t0 > k * 0.12; body += `<div style="display:flex;justify-content:space-between;align-items:center;padding:6px 30px;opacity:${on ? 1 : 0}"><span style="font-size:54px;color:#fff;font-weight:700">06:${String(k * 5).padStart(2, '0')}</span><span style="width:84px;height:44px;border-radius:22px;background:#3ad86a;display:inline-block"></span></div>`; } }
      html += `<div style="position:absolute;left:${o.x || 540}px;top:${o.y || 560}px;width:470px;height:880px;transform:translate(-50%,-50%) scale(${sc2}) rotate(${(o.rot || 0) + ring}deg);background:linear-gradient(#1a2440,#2a3a68);border:14px solid #141010;border-radius:70px;box-shadow:0 20px 0 rgba(0,0,0,.35);text-align:center;font-family:Poppins,Arial;overflow:hidden;padding-top:70px;box-sizing:border-box"><div style="position:absolute;top:18px;left:50%;width:120px;height:26px;margin-left:-60px;background:#141010;border-radius:13px"></div>${body}</div>`; continue; }
    if (o.kind === 'checks') { let b = ''; o.items.forEach((it, k) => { const on = t - o.t0 > k * 0.45; b += `<div style="font-size:56px;font-weight:800;color:#141010;opacity:${on ? 1 : 0.25};margin:10px 0">${on ? '✅' : '⬜'} ${it}</div>`; }); html += `<div class="tag" style="left:${o.x || 540}px;top:${o.y || 420}px;transform:translate(-50%,-50%) scale(${s});text-align:left;padding:24px 40px">${b}</div>`; continue; }
    if (o.kind === 'receipt') { let b = `<div style="font-size:46px;font-weight:900;text-align:center;border-bottom:5px dashed #141010;padding-bottom:10px;margin-bottom:10px">EXTRATO</div>`; o.items.forEach((it, k) => { const on = t - o.t0 > k * 0.25; b += `<div style="display:flex;justify-content:space-between;gap:40px;font-size:42px;font-weight:700;opacity:${on ? 1 : 0}"><span>${it[0]}</span><span style="color:#d81e1e">-R$ ${it[1]}</span></div>`; }); html += `<div class="tag" style="left:${o.x || 540}px;top:${o.y || 480}px;transform:translate(-50%,-50%) scale(${s}) rotate(2deg);font-family:'Courier New',monospace;padding:28px 40px;border-radius:8px;background:#fffdf4">${b}</div>`; continue; }
    if (o.kind === 'rain') { let l = ''; for (let i = 0; i < 140; i++) { const x = (i * 97.3) % 1180 - 50, sp = 1400 + (i % 7) * 120, y = ((t * sp + i * 311) % 2100) - 100; l += `<line x1="${x}" y1="${y}" x2="${x - 14}" y2="${y + 60}" stroke="rgba(200,220,255,${0.35 + (i % 3) * 0.15})" stroke-width="${3 + (i % 3)}"/>`; } html += `<svg style="position:absolute;left:0;top:0" width="1080" height="1920">${l}</svg>`; continue; }
    if (o.kind === 'raw') { html += `<div style="position:absolute;left:${o.x}px;top:${o.y}px;transform:translate(-50%,-50%) scale(${s})">${o.html}</div>`; continue; }
    if (o.kind === 'zzz') { for (let k = 0; k < 3; k++) { const tt = (t - o.t0 + k * 0.6) % 1.8; html += `<div style="position:absolute;left:${o.x + tt * 60 + k * 20}px;top:${o.y - tt * 160}px;font-size:${60 + k * 22}px;font-weight:900;color:#fff;-webkit-text-stroke:5px #141010;opacity:${1 - tt / 1.8}">Z</div>`; } continue; }
    html += `<div class="tag ${o.cls || ''}" style="${o.bg ? 'background:' + o.bg + ';' : ''}left:${o.x}px;top:${o.y}px;transform:translate(-50%,-50%) scale(${s}) rotate(${o.rot || 0}deg)">${o.html}</div>`; }
  document.getElementById('ov').innerHTML = html;
};
window.ready = true;
