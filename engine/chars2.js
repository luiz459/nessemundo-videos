// Bean characters v2 (reference style): big pale head sitting on the body, heavy-lidded eyes, thick outline.
const BLK = '#141010', OW = 11;
const W = 768, H = 1024;
function rr(c, x, y, w, h, r) { c.beginPath(); c.moveTo(x + r, y); c.arcTo(x + w, y, x + w, y + h, r); c.arcTo(x + w, y + h, x, y + h, r); c.arcTo(x, y + h, x, y, r); c.arcTo(x, y, x + w, y, r); c.closePath(); }
function ln(c, pts, w, col = BLK) { c.strokeStyle = col; c.lineWidth = w; c.beginPath(); c.moveTo(...pts[0]); for (let i = 1; i < pts.length; i++) c.lineTo(...pts[i]); c.stroke(); }
function qd(c, pts, w, col = BLK) { c.strokeStyle = col; c.lineWidth = w; c.beginPath(); c.moveTo(...pts[0]); c.quadraticCurveTo(...pts[1], ...pts[2]); c.stroke(); }
function shade(hex, k) { const n = parseInt(hex.slice(1), 16); let r = n >> 16, g = (n >> 8) & 255, b = n & 255; const f = v => Math.max(0, Math.min(255, Math.round(k < 0 ? v * (1 + k) : v + (255 - v) * k))); return `rgb(${f(r)},${f(g)},${f(b)})`; }
const ARMS = {
  idle: [[-34, 230], [34, 230]], wave: [[-34, 230], [110, -180]], point: [[-34, 230], [230, -10]], pointL: [[-230, -10], [34, 230]], hold: [[70, 130], [-70, 130]],
  hips: [[-95, 120], [95, 120]], up: [[-100, -190], [100, -190]], shrug: [[-110, 60], [110, 60]], hug: [[-34, 230], [200, 40]], hugL: [[-200, 40], [34, 230]], scroll: [[-100, 112], [100, 112]], pat: [[-210, -70], [34, 230]], cover: [[-118, -205], [118, -205]], phone: [[-34, 230], [60, -30]], pray: [[40, 40], [-40, 40]], tiles: [[-100, 120], [100, 120]], bag: [[-34, 230], [120, 150]], cup: [[-34, 230], [40, 40]], book: [[-60, 90], [60, 90]], press: [[-34, 230], [150, -240]], photo: [[-70, 120], [70, 120]], run: [[-120, 60], [120, 140]], fist: [[-34, 230], [160, -120]]
};
function eye(c, x, y, o, tilt, side, expr) {
  // o: openness 0..1, tilt: + = angry (inner down), - = sad
  if (expr === 'happy' || expr === 'closed') { c.strokeStyle = BLK; c.lineWidth = 9; c.beginPath(); if (expr === 'happy') c.arc(x, y + 10, 20, Math.PI * 1.15, Math.PI * 1.85); else c.arc(x, y - 6, 20, Math.PI * 0.15, Math.PI * 0.85); c.stroke(); return; }
  const rx = 19, ry = 27;
  if (expr === 'surprise') { c.fillStyle = '#fff'; c.beginPath(); c.ellipse(x, y, rx + 9, ry + 9, 0, 0, 7); c.fill(); c.lineWidth = 6; c.strokeStyle = BLK; c.stroke(); c.fillStyle = BLK; c.beginPath(); c.arc(x, y + 2, 12, 0, 7); c.fill(); return; }
  if (expr === 'cry') { c.fillStyle = '#7fd0ff'; c.beginPath(); c.ellipse(x + side * 4, y + 44, 9, 16, 0, 0, 7); c.fill(); }
  const ang = -side * tilt; const topY = y - ry + (1 - o) * ry * 1.6;
  c.save(); c.translate(x, topY); c.rotate(ang); c.beginPath(); c.rect(-60, 0, 120, 120); c.restore();
  c.save(); c.clip(); c.fillStyle = BLK; c.beginPath(); c.ellipse(x, y, rx, ry, 0, 0, 7); c.fill(); c.fillStyle = 'rgba(255,255,255,.85)'; c.beginPath(); c.arc(x - 6, y + 2, 4.5, 0, 7); c.fill(); c.restore();
  if (o < 0.98) { c.save(); c.translate(x, topY); c.rotate(ang); ln(c, [[-32, 0], [32, 0]], 8); c.restore(); }
}
function mouth(c, x, y, m, t, talk) {
  c.lineCap = 'round';
  if (talk) { const a = Math.max(0, Math.sin(t * 15) * 0.5 + Math.sin(t * 23) * 0.5); const h = 6 + a * 30; c.fillStyle = '#3a1210'; c.beginPath(); c.ellipse(x, y + 4, 24, h, 0, 0, 7); c.fill(); c.lineWidth = 6; c.strokeStyle = BLK; c.stroke(); if (h > 16) { c.fillStyle = '#e8606a'; c.beginPath(); c.ellipse(x, y + h * 0.55, 14, h * 0.35, 0, 0, Math.PI); c.fill(); } return; }
  if (m === 'grimace' || m === 'shout') {
    const w = m === 'shout' ? 96 : 104, h = m === 'shout' ? 70 : 52; c.fillStyle = '#fff'; rr(c, x - w / 2, y - h / 2, w, h, 18); c.fill(); c.lineWidth = 8; c.strokeStyle = BLK; c.stroke();
    c.save(); rr(c, x - w / 2, y - h / 2, w, h, 18); c.clip(); c.lineWidth = 5; for (let k = 1; k < 5; k++) ln(c, [[x - w / 2 + k * w / 5, y - h / 2], [x - w / 2 + k * w / 5, y + h / 2]], 5); ln(c, [[x - w / 2, y], [x + w / 2, y]], 5); c.restore(); return;
  }
  if (m === 'smile') { qd(c, [[x - 30, y - 4], [x, y + 22], [x + 30, y - 4]], 8); return; }
  if (m === 'grin') { c.fillStyle = '#3a1210'; c.beginPath(); c.moveTo(x - 38, y - 8); c.quadraticCurveTo(x, y + 52, x + 38, y - 8); c.closePath(); c.fill(); c.lineWidth = 7; c.strokeStyle = BLK; c.stroke(); c.fillStyle = '#fff'; c.fillRect(x - 26, y - 6, 52, 10); return; }
  if (m === 'frown') { qd(c, [[x - 26, y + 12], [x, y - 10], [x + 26, y + 12]], 8); return; }
  if (m === 'o') { c.fillStyle = '#3a1210'; c.beginPath(); c.ellipse(x, y + 6, 14, 20, 0, 0, 7); c.fill(); c.lineWidth = 6; c.strokeStyle = BLK; c.stroke(); return; }
  if (m === 'wavy') { c.strokeStyle = BLK; c.lineWidth = 7; c.beginPath(); c.moveTo(x - 28, y + 4); c.bezierCurveTo(x - 14, y - 10, x - 6, y + 14, x, y + 2); c.bezierCurveTo(x + 6, y - 10, x + 14, y + 14, x + 28, y); c.stroke(); return; }
  ln(c, [[x - 22, y + 4], [x + 22, y + 4]], 8);
}
function mustache(c, x, y, col, kind) {
  c.fillStyle = col; c.strokeStyle = BLK; c.lineWidth = 7; c.beginPath();
  if (kind === 'walrus') { c.moveTo(x, y - 8); c.bezierCurveTo(x + 30, y - 26, x + 70, y - 16, x + 78, y + 24); c.bezierCurveTo(x + 60, y + 6, x + 30, y + 10, x, y + 10); c.bezierCurveTo(x - 30, y + 10, x - 60, y + 6, x - 78, y + 24); c.bezierCurveTo(x - 70, y - 16, x - 30, y - 26, x, y - 8); }
  else { c.moveTo(x, y - 6); c.bezierCurveTo(x + 26, y - 26, x + 60, y - 18, x + 84, y + 12); c.bezierCurveTo(x + 58, y + 2, x + 30, y + 14, x, y + 8); c.bezierCurveTo(x - 30, y + 14, x - 58, y + 2, x - 84, y + 12); c.bezierCurveTo(x - 60, y - 18, x - 26, y - 26, x, y - 6); }
  c.closePath(); c.fill(); c.stroke();
}
function hat(c, x, y, R, ch) {
  const col = ch.hatColor || '#e9d39a', dk = shade(col, -0.25);
  if (ch.hat === 'straw') {
    const by = y - R * 0.42; c.fillStyle = col; c.beginPath(); c.ellipse(x, by, R * 1.5, R * 0.24, 0, 0, 7); c.fill(); c.lineWidth = OW; c.strokeStyle = BLK; c.stroke();
    c.save(); c.beginPath(); c.ellipse(x, by, R * 1.5, R * 0.24, 0, 0, 7); c.clip(); c.strokeStyle = dk; c.lineWidth = 3; for (let k = -10; k <= 10; k++) ln(c, [[x + k * R * 0.14, by - R * 0.05], [x + k * R * 0.17, by + R * 0.3]], 3, dk); c.restore();
    c.fillStyle = col; rr(c, x - R * 0.8, by - R * 0.86, R * 1.6, R * 0.92, R * 0.38); c.fill(); c.lineWidth = OW; c.stroke();
    c.save(); rr(c, x - R * 0.8, by - R * 0.86, R * 1.6, R * 0.92, R * 0.38); c.clip(); for (let k = 0; k < 7; k++) ln(c, [[x - R, by - R * 0.62 + k * R * 0.09], [x + R, by - R * 0.62 + k * R * 0.09]], 3, dk); c.fillStyle = ch.band || '#c8282a'; c.fillRect(x - R, by - R * 0.24, R * 2, R * 0.2); ln(c, [[x - R, by - R * 0.24], [x + R, by - R * 0.24]], 6); ln(c, [[x - R, by - R * 0.04], [x + R, by - R * 0.04]], 6); c.restore();
    c.lineWidth = OW; c.strokeStyle = BLK; rr(c, x - R * 0.8, by - R * 0.86, R * 1.6, R * 0.92, R * 0.38); c.stroke();
  } else if (ch.hat === 'cowboy') {
    const by = y - R * 0.45; c.fillStyle = col; c.beginPath(); c.moveTo(x - R * 1.55, by - R * 0.2); c.quadraticCurveTo(x - R * 1.3, by + R * 0.22, x, by + R * 0.2); c.quadraticCurveTo(x + R * 1.3, by + R * 0.22, x + R * 1.55, by - R * 0.2); c.quadraticCurveTo(x + R * 1.2, by - R * 0.04, x, by - R * 0.02); c.quadraticCurveTo(x - R * 1.2, by - R * 0.04, x - R * 1.55, by - R * 0.2); c.fill(); c.lineWidth = OW; c.strokeStyle = BLK; c.stroke();
    c.beginPath(); c.moveTo(x - R * 0.7, by + R * 0.02); c.lineTo(x - R * 0.62, by - R * 0.7); c.quadraticCurveTo(x - R * 0.3, by - R * 0.84, x, by - R * 0.66); c.quadraticCurveTo(x + R * 0.3, by - R * 0.84, x + R * 0.62, by - R * 0.7); c.lineTo(x + R * 0.7, by + R * 0.02); c.closePath(); c.fill(); c.stroke();
    c.save(); c.clip(); c.fillStyle = ch.band || '#8a5a2a'; c.fillRect(x - R, by - R * 0.24, R * 2, R * 0.2); c.restore(); ln(c, [[x - R * 0.68, by - R * 0.24], [x + R * 0.68, by - R * 0.24]], 6); ln(c, [[x, by - R * 0.64], [x, by - R * 0.3]], 4, dk);
  } else if (ch.hat === 'crown') {
    const by = y - R * 0.72; c.fillStyle = '#ffd23a'; c.beginPath(); c.moveTo(x - R * 0.62, by + R * 0.2); c.lineTo(x - R * 0.7, by - R * 0.42); c.lineTo(x - R * 0.35, by - R * 0.12); c.lineTo(x, by - R * 0.55); c.lineTo(x + R * 0.35, by - R * 0.12); c.lineTo(x + R * 0.7, by - R * 0.42); c.lineTo(x + R * 0.62, by + R * 0.2); c.closePath(); c.fill(); c.lineWidth = OW; c.strokeStyle = BLK; c.stroke();
    for (const [dx, col] of [[-0.35, '#e8342e'], [0, '#3a8ae8'], [0.35, '#2ab86a']]) { c.fillStyle = col; c.beginPath(); c.arc(x + dx * R, by + R * 0.04, R * 0.08, 0, 7); c.fill(); c.lineWidth = 5; c.stroke(); }
  } else if (ch.hat === 'cap') {
    c.fillStyle = col; c.beginPath(); c.arc(x, y - R * 0.4, R * 0.98, Math.PI * 1.02, Math.PI * 1.98); c.closePath(); c.fill(); c.lineWidth = OW; c.strokeStyle = BLK; c.stroke();
    c.beginPath(); c.ellipse(x + R * 0.55, y - R * 0.43, R * 0.75, R * 0.13, 0, 0, 7); c.fill(); c.stroke();
  }
}
export function drawChar(c, ch, s) {
  c.clearRect(0, 0, W, H); c.lineJoin = 'round'; c.lineCap = 'round';
  const t = s.t || 0, cx = 384, walk = s.walk != null;
  const bob = walk ? Math.abs(Math.sin(s.walk)) * 12 : Math.sin(t * 2.4) * 3, breath = walk ? 0 : Math.sin(t * 2.4) * 0.012;
  const R = 150 * (ch.headk || 1), tw = 230 * (ch.bodyk || 1), top = 372 - bob, bot = 700 - bob;
  const hx = cx + Math.sin(t * 1.2) * 4 * (s.sway ?? 1) + (s.lean || 0) + (s.shiver ? Math.sin(t * 60) * 4 : 0), hy = 252 - bob * 1.1 - (s.jump || 0);
  const skin = ch.skin || '#f7e9d6';
  if (ch.hair === 'long') { c.fillStyle = ch.hairColor; rr(c, hx - R - 10, hy - 30, 2 * R + 20, R * 2.0, 70); c.fill(); c.lineWidth = OW; c.strokeStyle = BLK; c.stroke(); }
  // legs
  for (const side of [-1, 1]) {
    let fx = cx + side * 52, lift = 0; if (walk) { const a = s.walk + (side > 0 ? Math.PI : 0); fx += Math.sin(a) * 80; lift = Math.max(0, Math.cos(a)) * 50; }
    const fy = 995 - lift, hxx = cx + side * 50; ln(c, [[hxx, bot - 10], [(hxx + fx) / 2 + side * 4, (bot + fy) / 2 - lift * 0.3], [fx, fy]], 11);
    c.fillStyle = BLK; c.beginPath(); c.ellipse(fx + side * 8, fy + 2, 20, 9, 0, 0, 7); c.fill();
  }
  // arms behind
  const pose = s.arms ? (typeof s.arms === 'string' ? ARMS[s.arms] : s.arms) : ARMS.idle;
  const hands = [];
  for (const side of [-1, 1]) {
    const sx = cx + side * (tw / 2 - 18), sy = top + 70; let [dx, dy] = pose[side < 0 ? 0 : 1];
    dx += Math.sin(t * 2.0 + side) * 4; dy += Math.sin(t * 2.4 + side) * 4;
    if (s.gest) { dx += side * 18 * Math.sin(t * 6 + side); dy += 22 * Math.sin(t * 5 + side * 2); }
    const ex = sx + dx * 0.5 + side * 26, ey = sy + dy * 0.5 + 8, hxp = sx + dx, hyp = sy + dy;
    ln(c, [[sx, sy], [ex, ey], [hxp, hyp]], 11); hands.push([hxp, hyp]);
  }
  // torso
  c.save(); c.translate(cx, (top + bot) / 2); c.scale(1 + breath, 1 - breath); c.translate(-cx, -(top + bot) / 2);
  const shirt = ch.shirt || '#4a90d8';
  c.save(); rr(c, cx - tw / 2, top, tw, bot - top, 70); c.clip();
  c.fillStyle = shirt; c.fillRect(0, 0, W, H);
  if (ch.plaid) { c.globalAlpha = 0.9; for (let x = cx - tw / 2 + 18; x < cx + tw / 2; x += 46) ln(c, [[x, top], [x, bot]], 6, ch.plaid); for (let y = top + 20; y < bot; y += 46) ln(c, [[0, y], [W, y]], 6, ch.plaid); c.globalAlpha = 1; }
  if (ch.stripes) { for (let x = cx - tw / 2 + 10; x < cx + tw / 2; x += 40) { c.fillStyle = ch.stripes; c.fillRect(x, top, 16, bot - top); } }
  if (ch.tie) { c.fillStyle = '#fff'; c.beginPath(); c.moveTo(cx - 40, top); c.lineTo(cx, top + 50); c.lineTo(cx + 40, top); c.fill(); c.fillStyle = ch.tie; c.beginPath(); c.moveTo(cx - 14, top + 30); c.lineTo(cx + 14, top + 30); c.lineTo(cx + 20, top + 200); c.lineTo(cx, top + 230); c.lineTo(cx - 20, top + 200); c.closePath(); c.fill(); c.lineWidth = 6; c.strokeStyle = BLK; c.stroke(); }
  if (ch.vest) { c.fillStyle = ch.vest; c.beginPath(); c.moveTo(cx - tw / 2, top); c.lineTo(cx - 34, top); c.lineTo(cx - 40, bot); c.lineTo(cx - tw / 2, bot); c.fill(); c.beginPath(); c.moveTo(cx + tw / 2, top); c.lineTo(cx + 34, top); c.lineTo(cx + 40, bot); c.lineTo(cx + tw / 2, bot); c.fill(); ln(c, [[cx - 34, top], [cx - 40, bot]], 6); ln(c, [[cx + 34, top], [cx + 40, bot]], 6); ln(c, [[cx - tw / 2 + 22, top + 30], [cx - tw / 2 + 24, bot - 50]], 3, 'rgba(255,255,255,.35)'); }
  if (ch.apron) { c.fillStyle = ch.apron; c.beginPath(); c.moveTo(cx - 60, top + 60); c.lineTo(cx + 60, top + 60); c.lineTo(cx + 62, top + 150); c.lineTo(cx + 95, top + 165); c.lineTo(cx + 100, bot + 10); c.lineTo(cx - 100, bot + 10); c.lineTo(cx - 95, top + 165); c.lineTo(cx - 62, top + 150); c.closePath(); c.fill(); c.lineWidth = 6; c.strokeStyle = BLK; c.stroke(); ln(c, [[cx - 60, top + 60], [cx - tw / 2 + 30, top]], 6); ln(c, [[cx + 60, top + 60], [cx + tw / 2 - 30, top]], 6); c.lineWidth = 5; rr(c, cx - 45, top + 200, 90, 60, 10); c.stroke(); ln(c, [[cx - 95, top + 168], [cx + 95, top + 168]], 6, shade(ch.apron, -0.3)); }
  if (ch.buttons !== false && !ch.apron && !ch.tie) { c.fillStyle = shade(shirt, -0.45); for (let k = 0; k < 4; k++) { c.beginPath(); c.arc(cx, top + 70 + k * 58, 7, 0, 7); c.fill(); } }
  if (ch.pocket) { c.lineWidth = 6; c.strokeStyle = shade(shirt, -0.45); rr(c, cx + 34, top + 90, 62, 56, 6); c.stroke(); }
  if (s.blush) { } if (ch.belt !== false) { c.fillStyle = ch.pants || '#2b3f6b'; c.fillRect(0, bot - 56, W, 80); c.fillStyle = '#1a1414'; c.fillRect(0, bot - 74, W, 22); c.fillStyle = ch.buckle || '#f0c040'; rr(c, cx - 18, bot - 78, 36, 30, 4); c.fill(); }
  c.fillStyle = 'rgba(255,255,255,0.13)'; c.fillRect(cx - tw / 2, top, 30, bot - top); c.fillStyle = 'rgba(0,0,0,0.13)'; c.fillRect(cx + tw / 2 - 40, top, 40, bot - top);
  c.restore(); rr(c, cx - tw / 2, top, tw, bot - top, 70); c.lineWidth = OW; c.strokeStyle = BLK; c.stroke();
  c.restore();
  // held prop
  if (s.prop === 'scroll') { const [a, b] = hands; const y = (a[1] + b[1]) / 2 - 10; c.fillStyle = '#f2e2b0'; rr(c, cx - 90, y - 70, 180, 120, 10); c.fill(); c.lineWidth = 7; c.strokeStyle = BLK; c.stroke(); for (let k = 0; k < 4; k++) ln(c, [[cx - 60, y - 40 + k * 22], [cx + 60 - (k % 2) * 30, y - 40 + k * 22]], 4, '#8a6a3a'); c.fillStyle = '#d8c48a'; for (const yy of [y - 76, y + 50]) { rr(c, cx - 100, yy, 200, 26, 13); c.fill(); c.stroke(); } }
  if (s.prop === 'photo') { const y = (hands[0][1] + hands[1][1]) / 2 - 30; c.fillStyle = '#c8944a'; rr(c, cx - 80, y - 100, 160, 130, 8); c.fill(); c.lineWidth = 8; c.strokeStyle = BLK; c.stroke(); c.fillStyle = '#e8f0f8'; c.fillRect(cx - 62, y - 82, 124, 94); c.fillStyle = '#f7e9d6'; c.beginPath(); c.arc(cx, y - 48, 24, 0, 7); c.fill(); c.lineWidth = 4; c.stroke(); c.fillStyle = '#2a1a14'; c.beginPath(); c.arc(cx, y - 74, 12, 0, 7); c.fill(); c.fillStyle = '#e8606a'; rr(c, cx - 26, y - 24, 52, 36, 12); c.fill(); c.stroke(); }
  if (s.prop === 'phone') { const [x, y] = hands[1]; c.save(); c.translate(x - 10, y - 40); c.rotate(-0.15); c.fillStyle = '#1a1a20'; rr(c, -34, -60, 68, 120, 12); c.fill(); c.lineWidth = 7; c.strokeStyle = BLK; c.stroke(); c.fillStyle = s.phoneGlow || '#7ab8f0'; rr(c, -26, -50, 52, 100, 6); c.fill(); c.restore(); }
  if (s.prop === 'bag') { const [x, y] = hands[1]; c.fillStyle = s.bagColor || '#f0c040'; rr(c, x - 60, y + 6, 120, 110, 10); c.fill(); c.lineWidth = 8; c.strokeStyle = BLK; c.stroke(); c.beginPath(); c.arc(x, y + 10, 30, Math.PI, 0); c.stroke(); }
  if (s.prop === 'tiles') { const y = (hands[0][1] + hands[1][1]) / 2; for (let k = 0; k < 4; k++) { c.fillStyle = '#c8603a'; rr(c, cx - 110, y - 40 - k * 26, 220, 34, 12); c.fill(); c.lineWidth = 6; c.strokeStyle = BLK; c.stroke(); } }
  if (s.prop === 'cup') { const [x, y] = hands[1]; c.fillStyle = '#fff'; rr(c, x - 34, y - 70, 68, 76, 12); c.fill(); c.lineWidth = 8; c.strokeStyle = BLK; c.stroke(); c.beginPath(); c.arc(x + 38, y - 34, 18, -1.4, 1.4); c.stroke(); c.fillStyle = '#e8342e'; c.fillRect(x - 30, y - 44, 60, 14); c.strokeStyle = 'rgba(120,120,120,.6)'; c.lineWidth = 5; for (const k of [-12, 8]) { c.beginPath(); c.moveTo(x + k, y - 84); c.quadraticCurveTo(x + k + 12, y - 104 - Math.sin(t * 3 + k) * 6, x + k, y - 126); c.stroke(); } }
  if (s.prop === 'book') { const y = (hands[0][1] + hands[1][1]) / 2 - 20; c.fillStyle = '#3a6ac8'; rr(c, cx - 96, y - 70, 192, 120, 10); c.fill(); c.lineWidth = 8; c.strokeStyle = BLK; c.stroke(); c.fillStyle = '#fffaf0'; rr(c, cx - 86, y - 80, 84, 116, 6); c.fill(); c.stroke(); rr(c, cx + 2, y - 80, 84, 116, 6); c.fill(); c.stroke(); for (let k = 0; k < 4; k++) { ln(c, [[cx - 74, y - 58 + k * 22], [cx - 14, y - 58 + k * 22]], 4, '#999'); ln(c, [[cx + 14, y - 58 + k * 22], [cx + 74, y - 58 + k * 22]], 4, '#999'); } }
  for (const [x, y] of hands) { c.fillStyle = BLK; c.beginPath(); c.arc(x, y, 16, 0, 7); c.fill(); }
  // head
  const g = c.createRadialGradient(hx - R * 0.35, hy - R * 0.4, R * 0.1, hx, hy, R * 1.05); g.addColorStop(0, '#fffaf2'); g.addColorStop(0.6, skin); g.addColorStop(1, shade(skin, -0.12));
  c.fillStyle = g; c.beginPath(); c.arc(hx, hy, R, 0, 7); c.fill();
  const hc = ch.hairColor || '#2a1a12';
  c.save(); c.beginPath(); c.arc(hx, hy, R, 0, 7); c.clip();
  if (ch.hair === 'short' || ch.hair === 'bun' || ch.hair === 'long') { c.fillStyle = hc; c.beginPath(); c.ellipse(hx, hy - R * 0.78, R * 1.08, R * 0.55, 0, 0, 7); c.fill(); if (ch.hair !== 'short') { c.beginPath(); c.ellipse(hx - R * 0.95, hy - R * 0.1, R * 0.28, R * 0.7, 0, 0, 7); c.ellipse(hx + R * 0.95, hy - R * 0.1, R * 0.28, R * 0.7, 0, 0, 7); c.fill(); } }
  if (ch.hair === 'spiky') { c.fillStyle = hc; c.beginPath(); c.moveTo(hx - R, hy - R * 0.4); for (let k = 0; k <= 8; k++) c.lineTo(hx - R + k * R / 4, hy - R * (k % 2 ? 1.05 : 0.62)); c.lineTo(hx + R, hy - R * 0.4); c.lineTo(hx + R, hy - R * 1.2); c.lineTo(hx - R, hy - R * 1.2); c.fill(); }
  if (ch.sideburns || ch.hair === 'bald') { c.fillStyle = ch.hair === 'bald' ? (ch.hairColor || '#ddd') : hc; c.beginPath(); c.ellipse(hx - R * 0.92, hy - R * 0.28, R * 0.2, R * 0.26, 0, 0, 7); c.ellipse(hx + R * 0.92, hy - R * 0.28, R * 0.2, R * 0.26, 0, 0, 7); c.fill(); }
  c.fillStyle = 'rgba(255,120,120,.28)'; c.beginPath(); c.ellipse(hx - R * 0.55, hy + R * 0.22, R * 0.2, R * 0.13, 0, 0, 7); c.ellipse(hx + R * 0.55, hy + R * 0.22, R * 0.2, R * 0.13, 0, 0, 7); c.fill();
  c.restore();
  c.lineWidth = OW; c.strokeStyle = BLK; c.beginPath(); c.arc(hx, hy, R, 0, 7); c.stroke();
  if (ch.hair === 'bun') { c.fillStyle = hc; c.beginPath(); c.arc(hx, hy - R - 22, 42, 0, 7); c.fill(); c.lineWidth = OW; c.stroke(); }
  // face
  const expr = s.expr || 'neutral', lk = s.look || [0, 0], bl = s.blink || 0;
  const E = { neutral: [0.62, 0.05, 'line'], smile: [0.7, -0.02, 'smile'], happy: [1, 0, 'grin'], sad: [0.6, -0.32, 'frown'], worried: [0.75, -0.3, 'wavy'], cry: [0.5, -0.38, 'frown'], angry: [0.5, 0.38, 'grimace'], furious: [0.55, 0.45, 'shout'], surprise: [1, 0, 'o'], sly: [0.45, 0.12, 'line'], closed: [1, 0, 'smile'], tired: [0.35, -0.1, 'line'], love: [0.8, -0.15, 'smile'] }[expr] || [0.6, 0, 'line'];
  const ey = hy - R * 0.02 + lk[1] * 8;
  for (const side of [-1, 1]) eye(c, hx + side * R * 0.33 + lk[0] * 12, ey, Math.max(0.08, E[0] * (1 - bl)), E[1], side, bl > 0.6 && expr !== 'happy' && expr !== 'closed' ? 'blink' : expr);
  if (bl > 0.6 && expr !== 'happy' && expr !== 'closed') for (const side of [-1, 1]) ln(c, [[hx + side * R * 0.33 - 24, ey + 6], [hx + side * R * 0.33 + 24, ey + 6]], 8);
  const my = hy + R * 0.5;
  if (ch.mustache) mustache(c, hx + lk[0] * 6, my - 26, ch.mustacheColor || '#5a3a22', ch.mustache);
  mouth(c, hx + lk[0] * 6, my + (ch.mustache ? 8 : 0), s.mouth || E[2], t, s.talk);
  if (ch.glasses) { c.lineWidth = 7; c.strokeStyle = BLK; for (const side of [-1, 1]) { c.beginPath(); c.arc(hx + side * R * 0.33, ey, 36, 0, 7); c.stroke(); } ln(c, [[hx - R * 0.33 + 36, ey], [hx + R * 0.33 - 36, ey]], 6); }
  if (s.ticks) { c.save(); c.strokeStyle = '#1a8aff'; c.lineCap = 'round'; c.lineJoin = 'round'; const big = s.tickBig ? 2.2 : 1; c.lineWidth = 12 * big; const bx = hx + R * (s.tickBig ? -0.1 : 0.42), by = hy + R * (s.tickBig ? 0.3 : 0.25); for (let k = 0; k < s.ticks; k++) { const ox = bx + k * 26 * big - (s.ticks - 1) * 13 * big; c.beginPath(); c.moveTo(ox - 18 * big, by); c.lineTo(ox - 4 * big, by + 14 * big); c.lineTo(ox + 22 * big, by - 18 * big); c.stroke(); } c.restore(); }
  if (s.forehead) { const L = s.forehead.split('|'); c.save(); c.textAlign = 'center'; c.textBaseline = 'middle'; c.font = `900 ${L.length > 1 ? 34 : 40}px Poppins, Arial Black`; c.lineWidth = 7; c.strokeStyle = '#fff'; c.fillStyle = s.foreheadColor || '#d81e1e'; L.forEach((l, i) => { const yy = hy - R * 0.5 + (i - (L.length - 1) / 2) * 38; c.strokeText(l, hx, yy, R * 1.6); c.fillText(l, hx, yy, R * 1.6); }); c.restore(); }
  if (ch.headset) { c.strokeStyle = BLK; c.lineWidth = 14; c.beginPath(); c.arc(hx, hy, R * 1.04, Math.PI * 1.05, Math.PI * 1.95); c.stroke(); c.fillStyle = '#333'; for (const sd of [-1, 1]) { rr(c, hx + sd * R * 1.02 - 22, hy - 40, 44, 80, 16); c.fill(); c.lineWidth = 6; c.stroke(); } c.lineWidth = 8; c.beginPath(); c.moveTo(hx + R * 1.0, hy + 30); c.quadraticCurveTo(hx + R * 0.9, hy + R * 0.7, hx + R * 0.35, hy + R * 0.62); c.stroke(); c.fillStyle = '#333'; c.beginPath(); c.arc(hx + R * 0.33, hy + R * 0.62, 14, 0, 7); c.fill(); }
  if (ch.hat) hat(c, hx, hy, R, ch);
}
