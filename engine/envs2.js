import * as THREE from 'three';
let seed = 11; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
function cvs(w, h) { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; }
function tex(c, rep) { const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.wrapS = t.wrapT = THREE.RepeatWrapping; if (rep) t.repeat.set(...rep); t.anisotropy = 8; return t; }
function skyTex(night) { const c = cvs(64, 512), g = c.getContext('2d'), gr = g.createLinearGradient(0, 0, 0, 512); if (night) { gr.addColorStop(0, '#0a1230'); gr.addColorStop(0.6, '#26386a'); gr.addColorStop(1, '#4a5a8a'); } else { gr.addColorStop(0, '#4f9be0'); gr.addColorStop(0.5, '#a9d2f2'); gr.addColorStop(1, '#f4e6c8'); } g.fillStyle = gr; g.fillRect(0, 0, 64, 512); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t; }
function dirtTex() { const s = 512, c = cvs(s, s), g = c.getContext('2d'); g.fillStyle = '#a85a36'; g.fillRect(0, 0, s, s); for (let i = 0; i < 9000; i++) { const v = rnd(); g.fillStyle = v < 0.5 ? 'rgba(80,36,18,.18)' : 'rgba(220,150,100,.16)'; const r = 1 + rnd() * 5; g.beginPath(); g.arc(rnd() * s, rnd() * s, r, 0, 7); g.fill(); } for (let i = 0; i < 160; i++) { g.fillStyle = 'rgba(120,110,100,.5)'; g.beginPath(); g.ellipse(rnd() * s, rnd() * s, 3 + rnd() * 5, 2 + rnd() * 3, rnd() * 3, 0, 7); g.fill(); } return c; }
function leafTex() { const c = cvs(64, 128), g = c.getContext('2d'); g.fillStyle = '#ffffff'; g.beginPath(); g.moveTo(32, 2); g.quadraticCurveTo(64, 50, 32, 126); g.quadraticCurveTo(0, 50, 32, 2); g.fill(); g.strokeStyle = 'rgba(0,0,0,.35)'; g.lineWidth = 3; g.beginPath(); g.moveTo(32, 8); g.lineTo(32, 120); g.stroke(); g.lineWidth = 1.5; for (let k = 0; k < 6; k++) { g.beginPath(); g.moveTo(32, 25 + k * 16); g.lineTo(14, 15 + k * 16); g.moveTo(32, 25 + k * 16); g.lineTo(50, 15 + k * 16); g.stroke(); } const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t; }
function wallTex(col) { const c = cvs(256, 256), g = c.getContext('2d'); g.fillStyle = col; g.fillRect(0, 0, 256, 256); for (let i = 0; i < 2500; i++) { g.fillStyle = rnd() < .5 ? 'rgba(0,0,0,.05)' : 'rgba(255,255,255,.07)'; g.fillRect(rnd() * 256, rnd() * 256, 2 + rnd() * 4, 2 + rnd() * 4); } g.fillStyle = 'rgba(80,50,30,.25)'; g.fillRect(0, 226, 256, 30); return tex(c); }
const std = (color, o = {}) => new THREE.MeshStandardMaterial({ color, roughness: 0.85, ...o });
function box(w, h, d, mat, x, y, z) { const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), mat); m.position.set(x, y, z); m.castShadow = true; m.receiveShadow = true; return m; }
const LEAF = { geo: null, mat: null };
function bush(grp, x, y, z, rx, ry, n, dark) {
  if (!LEAF.geo) { LEAF.geo = new THREE.PlaneGeometry(0.32, 0.64); LEAF.geo.translate(0, 0.32, 0); LEAF.mat = new THREE.MeshStandardMaterial({ map: leafTex(), alphaTest: 0.5, side: THREE.DoubleSide, roughness: 0.6 }); }
  const core = new THREE.Mesh(new THREE.IcosahedronGeometry(1, 2), std(dark || '#1f4a1c')); core.scale.set(rx * 0.85, ry * 0.85, rx * 0.85); core.position.set(x, y, z); core.castShadow = true; core.receiveShadow = true; grp.add(core);
  const im = new THREE.InstancedMesh(LEAF.geo, LEAF.mat, n); const m = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler(), p = new THREE.Vector3(), sc = new THREE.Vector3(), col = new THREE.Color();
  for (let i = 0; i < n; i++) { const u = rnd() * 2 - 1, th = rnd() * 6.283, r = Math.sqrt(1 - u * u), k = 0.85 + rnd() * 0.2; p.set(x + Math.cos(th) * r * rx * k, y + u * ry * k, z + Math.sin(th) * r * rx * k); e.set(rnd() * 6.28, rnd() * 6.28, rnd() * 6.28); q.setFromEuler(e); const s = 0.8 + rnd() * 0.6; sc.set(s, s, s); m.compose(p, q, sc); im.setMatrixAt(i, m); col.setHSL(0.27 + rnd() * 0.07, 0.5 + rnd() * 0.2, 0.22 + rnd() * 0.16); im.setColorAt(i, col); }
  im.castShadow = true; im.receiveShadow = true; grp.add(im);
}
function tree(grp, x, z, s) { const tr = new THREE.Mesh(new THREE.CylinderGeometry(0.18 * s, 0.3 * s, 3 * s, 8), std('#5a3a22')); tr.position.set(x, 1.5 * s, z); tr.castShadow = true; grp.add(tr); bush(grp, x, 3.9 * s, z, 2.0 * s, 1.6 * s, 1100); }
function house(grp, x, z, w, h, d, col, face, night) {
  const g = new THREE.Group(); const wm = new THREE.MeshStandardMaterial({ map: wallTex(col), roughness: 0.9 });
  const b = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), wm); b.position.y = h / 2; b.castShadow = b.receiveShadow = true; g.add(b);
  const roof = new THREE.Mesh(new THREE.CylinderGeometry(d * 0.62, d * 0.62, w + 0.6, 3, 1), std('#b4532e', { flatShading: true })); roof.rotation.z = Math.PI / 2; roof.rotation.x = Math.PI / 2 * 0; roof.position.y = h + d * 0.28; roof.scale.set(1, 1, 0.55); roof.castShadow = true; g.add(roof);
  const fm = std('#ffffff'), wd = std('#6a4a2a'), gl = night ? new THREE.MeshBasicMaterial({ color: '#ffc870' }) : std('#9fd0f0', { roughness: 0.2, metalness: 0.1 });
  const fz = d / 2 + 0.02; g.add(box(1.2, 2.2, 0.12, wd, -w * 0.18, 1.1, fz)); for (const wx of [w * 0.22]) { g.add(box(1.3, 1.2, 0.1, fm, wx, h * 0.55, fz)); g.add(box(1.05, 0.95, 0.12, gl, wx, h * 0.55, fz + 0.01)); }
  g.position.set(x, 0, z); g.rotation.y = face; grp.add(g);
}

function signTex(txt, bg, fg) { const c = cvs(1024, 256), g = c.getContext('2d'); g.fillStyle = bg; g.fillRect(0, 0, 1024, 256); g.lineWidth = 18; g.strokeStyle = '#141010'; g.strokeRect(9, 9, 1006, 238); g.fillStyle = fg; g.font = '900 150px Poppins, Arial Black'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(txt, 512, 136); return tex(c); }
function tileTex(a, b) { const c = cvs(256, 256), g = c.getContext('2d'); g.fillStyle = a; g.fillRect(0, 0, 256, 256); for (let y = 0; y < 4; y++) for (let x = 0; x < 4; x++) { g.fillStyle = (x + y) % 2 ? a : b; g.fillRect(x * 64 + 2, y * 64 + 2, 60, 60); } return tex(c, [6, 3]); }
function woodTex() { const c = cvs(256, 256), g = c.getContext('2d'); for (let i = 0; i < 8; i++) { g.fillStyle = `hsl(28,${48 + rnd() * 10}%,${30 + rnd() * 8}%)`; g.fillRect(0, i * 32, 256, 32); g.fillStyle = 'rgba(0,0,0,.35)'; g.fillRect(0, i * 32, 256, 2); } return tex(c, [3, 4]); }
function room(grp, o, kind) {
  const night = kind.endsWith('noite'), cold = kind === 'casa_fria';
  const wall = cold ? new THREE.MeshStandardMaterial({ map: wallTex('#9aa4b0'), roughness: 1 }) : new THREE.MeshStandardMaterial({ map: tileTex('#f4e2b0', '#e8cc8c'), roughness: 0.8 });
  const side = cold ? wall : new THREE.MeshStandardMaterial({ map: wallTex('#f0d8a8'), roughness: 0.9 });
  const back = new THREE.Mesh(new THREE.PlaneGeometry(18, 9), wall); back.position.set(0, 4.5, -4.5); back.receiveShadow = true; grp.add(back);
  for (const s of [-1, 1]) { const w = new THREE.Mesh(new THREE.PlaneGeometry(16, 9), side); w.position.set(s * 7, 4.5, 3); w.rotation.y = -s * Math.PI / 2; w.receiveShadow = true; grp.add(w); }
  const fl = new THREE.Mesh(new THREE.PlaneGeometry(18, 18), cold ? std('#6a6a70') : new THREE.MeshStandardMaterial({ map: woodTex(), roughness: 0.7 })); fl.rotation.x = -Math.PI / 2; fl.receiveShadow = true; grp.add(fl);
  const ceil = new THREE.Mesh(new THREE.PlaneGeometry(18, 18), std(cold ? '#7a8088' : '#e8d0a0')); ceil.rotation.x = Math.PI / 2; ceil.position.y = 7.5; grp.add(ceil);
  const winC = night ? '#1a2a5a' : cold ? '#b8c8d8' : '#cfeeff'; const wn = new THREE.Mesh(new THREE.PlaneGeometry(2.6, 2.4), new THREE.MeshBasicMaterial({ color: winC })); wn.position.set(cold ? 2.5 : -3.2, 4.0, -4.45); grp.add(wn);
  const fm = std(cold ? '#5a5a60' : '#7a4a26'); const wx = wn.position.x; grp.add(box(2.9, 0.18, 0.15, fm, wx, 5.25, -4.4), box(2.9, 0.18, 0.15, fm, wx, 2.75, -4.4), box(0.18, 2.6, 0.15, fm, wx - 1.38, 4, -4.4), box(0.18, 2.6, 0.15, fm, wx + 1.38, 4, -4.4), box(0.1, 2.4, 0.12, fm, wx, 4, -4.4));
  if (night) { const moon = new THREE.Mesh(new THREE.CircleGeometry(0.35, 24), new THREE.MeshBasicMaterial({ color: '#fff6d8' })); moon.position.set(wx + 0.6, 4.6, -4.43); grp.add(moon); }
  if (!cold) {
    const door = new THREE.Mesh(new THREE.PlaneGeometry(1.9, 3.8), new THREE.MeshBasicMaterial({ color: night ? '#3a2c30' : '#3a2a1e' })); door.position.set(4.6, 1.9, -4.44); grp.add(door); grp.add(box(2.3, 0.2, 0.2, std('#6a4020'), 4.6, 3.9, -4.4), box(0.2, 3.9, 0.2, std('#6a4020'), 3.55, 1.95, -4.4), box(0.2, 3.9, 0.2, std('#6a4020'), 5.65, 1.95, -4.4));
    grp.add(box(3.4, 2.3, 1.4, std('#4a4a54'), 0.8, 1.15, -3.7)); grp.add(box(3.6, 0.18, 1.6, std('#2a2a30'), 0.8, 2.38, -3.7));
    const pc = ['#c8603a', '#9a9aa8', '#d0844a']; for (let i = 0; i < 3; i++) { const p = new THREE.Mesh(new THREE.CylinderGeometry(0.45, 0.38, 0.6 + i * 0.12, 18), std(pc[i])); p.position.set(-0.2 + i * 1.0, 2.75, -3.7); p.castShadow = true; grp.add(p); }
    grp.add(box(4, 0.15, 0.8, std('#7a4a26'), -3, 5.8, -4.1)); for (let i = 0; i < 5; i++) { const j = new THREE.Mesh(new THREE.CylinderGeometry(0.2, 0.2, 0.5, 12), std(['#e8c040', '#c84a3a', '#6aa84a', '#e8e0d0', '#a86a3a'][i])); j.position.set(-4.4 + i * 0.7, 6.13, -4.1); grp.add(j); }
    for (let i = 0; i < 4; i++) { const p = new THREE.Mesh(new THREE.SphereGeometry(0.32, 14, 10), std('#a8a8b4', { metalness: 0.4, roughness: 0.4 })); p.position.set(-1.5 + i * 0.8, 4.6, -4.2); grp.add(p); grp.add(box(0.04, 1.0, 0.04, std('#3a2a1e'), -1.5 + i * 0.8, 5.2, -4.2)); }
  } else { grp.add(box(1.0, 1.6, 1.0, std('#5a4a3a'), -2.6, 0.8, -3)); grp.add(box(2.4, 0.15, 1.4, std('#5a4a3a'), -3.6, 1.6, -3.2)); }
  const lamp = new THREE.PointLight(cold ? '#a8c0ff' : '#ffc070', cold ? 18 : (night ? 70 : 40), 20); lamp.position.set(0, 6.5, 1); grp.add(lamp);
  const bulb = new THREE.Mesh(new THREE.SphereGeometry(0.25, 12, 8), new THREE.MeshBasicMaterial({ color: cold ? '#d8e4ff' : '#fff0c0' })); bulb.position.set(0, 6.6, 0.5); grp.add(bulb); grp.add(box(0.03, 0.9, 0.03, std('#222'), 0, 7.05, 0.5));
}
function bedroom(grp, kind) {
  const day = kind === 'quarto_dia';
  const wall = new THREE.MeshStandardMaterial({ map: wallTex(day ? '#cfe0ea' : '#9ab0c8'), roughness: 1 });
  const back = new THREE.Mesh(new THREE.PlaneGeometry(18, 9), wall); back.position.set(0, 4.5, -4.5); back.receiveShadow = true; grp.add(back);
  for (const s of [-1, 1]) { const w = new THREE.Mesh(new THREE.PlaneGeometry(16, 9), wall); w.position.set(s * 7, 4.5, 3); w.rotation.y = -s * Math.PI / 2; w.receiveShadow = true; grp.add(w); }
  const fl = new THREE.Mesh(new THREE.PlaneGeometry(18, 18), new THREE.MeshStandardMaterial({ map: woodTex(), roughness: 0.7 })); fl.rotation.x = -Math.PI / 2; fl.receiveShadow = true; grp.add(fl);
  const ceil = new THREE.Mesh(new THREE.PlaneGeometry(18, 18), std('#e8e4dc')); ceil.rotation.x = Math.PI / 2; ceil.position.y = 7.5; grp.add(ceil);
  const wn = new THREE.Mesh(new THREE.PlaneGeometry(2.8, 2.6), new THREE.MeshBasicMaterial({ map: skyTex(false) })); if (!day) wn.material = new THREE.MeshBasicMaterial({ color: '#f0a070' }); wn.position.set(3.2, 4.2, -4.45); grp.add(wn);
  const fm = std('#f2f2f2'); grp.add(box(3.1, 0.18, 0.15, fm, 3.2, 5.5, -4.4), box(3.1, 0.18, 0.15, fm, 3.2, 2.9, -4.4), box(0.18, 2.8, 0.15, fm, 1.7, 4.2, -4.4), box(0.18, 2.8, 0.15, fm, 4.7, 4.2, -4.4), box(0.1, 2.6, 0.12, fm, 3.2, 4.2, -4.4));
  const cur = std('#e8605a'); grp.add(box(0.7, 3.4, 0.2, cur, 1.3, 4.2, -4.3), box(0.7, 3.4, 0.2, cur, 5.1, 4.2, -4.3));
  grp.add(box(2.4, 4.6, 1.4, std('#b88a5a'), -4.6, 2.3, -3.7)); grp.add(box(0.06, 4.2, 0.05, std('#5a3a1e'), -4.6, 2.3, -2.98));
  const pst = new THREE.Mesh(new THREE.PlaneGeometry(1.6, 2.2), new THREE.MeshBasicMaterial({ map: signTex('GO!', '#ffd23a', '#e8342e') })); pst.position.set(-1.6, 4.6, -4.44); grp.add(pst);
  grp.add(box(1.2, 1.1, 1.0, std('#8a6a4a'), -2.2, 0.55, -3.8)); const lb = new THREE.Mesh(new THREE.SphereGeometry(0.32, 14, 10), new THREE.MeshBasicMaterial({ color: '#ffe0a0' })); lb.position.set(-2.2, 1.6, -3.8); grp.add(lb);
  const rug = new THREE.Mesh(new THREE.CircleGeometry(2.2, 32), std('#d86a5a')); rug.rotation.x = -Math.PI / 2; rug.position.set(0.5, 0.01, 0.5); rug.receiveShadow = true; grp.add(rug);
  const lamp = new THREE.PointLight(day ? '#fff4e0' : '#ffb070', day ? 30 : 18, 20); lamp.position.set(1, 6, 1); grp.add(lamp);
}
function office(grp) {
  const wall = new THREE.MeshStandardMaterial({ map: wallTex('#e8ecef'), roughness: 1 });
  const back = new THREE.Mesh(new THREE.PlaneGeometry(24, 9), wall); back.position.set(0, 4.5, -7); back.receiveShadow = true; grp.add(back);
  for (const s of [-1, 1]) { const w = new THREE.Mesh(new THREE.PlaneGeometry(20, 9), wall); w.position.set(s * 10, 4.5, 2); w.rotation.y = -s * Math.PI / 2; grp.add(w); }
  const fl = new THREE.Mesh(new THREE.PlaneGeometry(24, 24), std('#8a96a4')); fl.rotation.x = -Math.PI / 2; fl.receiveShadow = true; grp.add(fl);
  const ceil = new THREE.Mesh(new THREE.PlaneGeometry(24, 24), std('#f4f4f4')); ceil.rotation.x = Math.PI / 2; ceil.position.y = 7.5; grp.add(ceil);
  for (let i = -2; i <= 2; i++) { const wn = new THREE.Mesh(new THREE.PlaneGeometry(3.2, 3.6), new THREE.MeshBasicMaterial({ map: skyTex(false) })); wn.position.set(i * 4.2, 4.4, -6.95); grp.add(wn); grp.add(box(3.4, 0.15, 0.12, std('#555c66'), i * 4.2, 2.6, -6.9)); }
  for (let r = 0; r < 3; r++) for (let i = -2; i <= 2; i++) { if (r === 0 && Math.abs(i) < 1) continue; const z = -5 + r * 2.4 - 0.0, x = i * 3.2; grp.add(box(2.4, 0.12, 1.1, std('#f2efe8'), x, 1.55, z)); grp.add(box(0.1, 1.5, 1.0, std('#888'), x - 1.1, 0.75, z), box(0.1, 1.5, 1.0, std('#888'), x + 1.1, 0.75, z)); const mon = box(1.1, 0.7, 0.08, std('#1a1a20'), x, 2.1, z - 0.3); grp.add(mon); const sc = new THREE.Mesh(new THREE.PlaneGeometry(1.0, 0.6), new THREE.MeshBasicMaterial({ color: '#7ab8f0' })); sc.position.set(x, 2.1, z - 0.25); grp.add(sc); }
  bush(grp, -8.5, 1.2, -5.5, 0.9, 1.2, 500); bush(grp, 8.5, 1.2, -5.5, 0.9, 1.2, 500);
  for (let i = -1; i <= 1; i++) { const p = new THREE.Mesh(new THREE.PlaneGeometry(3, 0.4), new THREE.MeshBasicMaterial({ color: '#ffffff' })); p.rotation.x = Math.PI / 2; p.position.set(i * 4, 7.45, -2); grp.add(p); }
  const lamp = new THREE.PointLight('#ffffff', 40, 26); lamp.position.set(0, 6.8, 0); grp.add(lamp);
}
function bus(grp, o) {
  const wall = std('#e8e4dc'); const fl = new THREE.Mesh(new THREE.PlaneGeometry(6, 30), std('#5a5a64')); fl.rotation.x = -Math.PI / 2; fl.receiveShadow = true; grp.add(fl);
  for (const s of [-1, 1]) { const w = new THREE.Mesh(new THREE.PlaneGeometry(30, 1.6), wall); w.position.set(s * 2.6, 0.8, -8); w.rotation.y = -s * Math.PI / 2; grp.add(w); const top = new THREE.Mesh(new THREE.PlaneGeometry(30, 1.2), wall); top.position.set(s * 2.6, 4.0, -8); top.rotation.y = -s * Math.PI / 2; grp.add(top);
    const win = new THREE.Mesh(new THREE.PlaneGeometry(30, 1.8), new THREE.MeshBasicMaterial({ map: skyTex(false) })); win.position.set(s * 2.62, 2.5, -8); win.rotation.y = -s * Math.PI / 2; grp.add(win);
    for (let i = 0; i < 12; i++) { const z = 2 - i * 2.2; grp.add(box(1.4, 0.25, 0.9, std('#2a5ab8'), s * 1.5, 0.9, z)); grp.add(box(1.4, 1.2, 0.2, std('#2a5ab8'), s * 1.5, 1.5, z + 0.45)); grp.add(box(0.12, 0.8, 0.12, std('#888'), s * 1.5, 0.45, z)); }
    for (let i = 0; i < 30; i++) { const tr = new THREE.Mesh(new THREE.BoxGeometry(0.2, 3 + (i % 3), 2), std(['#3a8a3a', '#c8a070', '#8ab0d0'][i % 3])); tr.position.set(s * 4.5, 2, 6 - i * 2); grp.add(tr); } }
  const ceil = new THREE.Mesh(new THREE.PlaneGeometry(6, 30), std('#f0f0f0')); ceil.rotation.x = Math.PI / 2; ceil.position.set(0, 4.6, -8); grp.add(ceil);
  for (let i = 0; i < 8; i++) grp.add(box(0.08, 4.6, 0.08, std('#f0c020', { metalness: 0.5, roughness: 0.3 }), 0.75, 2.3, 1 - i * 3.3)); grp.add(box(0.08, 0.08, 30, std('#f0c020'), 0.75, 4.2, -8));
  const lamp = new THREE.PointLight('#ffffff', 30, 20); lamp.position.set(0, 4.2, 0); grp.add(lamp);
}
function beach(grp, o) {
  const sandC = cvs(256, 256), g = sandC.getContext('2d'); g.fillStyle = '#f0d8a0'; g.fillRect(0, 0, 256, 256); for (let i = 0; i < 4000; i++) { g.fillStyle = rnd() < 0.5 ? 'rgba(180,140,80,.2)' : 'rgba(255,250,230,.3)'; g.fillRect(rnd() * 256, rnd() * 256, 2, 2); }
  const sand = new THREE.Mesh(new THREE.PlaneGeometry(240, 240), new THREE.MeshStandardMaterial({ map: tex(sandC, [40, 40]), roughness: 1 })); sand.rotation.x = -Math.PI / 2; sand.receiveShadow = true; grp.add(sand);
  const sea = new THREE.Mesh(new THREE.PlaneGeometry(400, 200), new THREE.MeshStandardMaterial({ color: '#2a9ad0', roughness: 0.2, metalness: 0.1 })); sea.rotation.x = -Math.PI / 2; sea.position.set(0, 0.03, -110); grp.add(sea); o.sea = sea;
  const foam = new THREE.Mesh(new THREE.PlaneGeometry(400, 1.2), new THREE.MeshBasicMaterial({ color: '#ffffff' })); foam.rotation.x = -Math.PI / 2; foam.position.set(0, 0.04, -10.2); grp.add(foam); o.foam = foam;
  for (const [x, z, s] of [[-5, -2, 1.2], [5.5, -4, 1.0], [-9, -7, 1.1], [9, 0, 1.3]]) { const tr = new THREE.Mesh(new THREE.CylinderGeometry(0.18 * s, 0.3 * s, 6 * s, 8), std('#8a6a3a')); tr.position.set(x, 3 * s, z); tr.rotation.z = 0.12; tr.castShadow = true; grp.add(tr); for (let k = 0; k < 7; k++) { const lf = new THREE.Mesh(new THREE.ConeGeometry(0.5 * s, 3.2 * s, 4), std('#3a9a3a', { flatShading: true })); lf.position.set(x + 0.4 * s, 6 * s, z); lf.rotation.set(Math.PI / 2 + 0.5, k * 0.9, 0); lf.translateY(1.4 * s); lf.castShadow = true; grp.add(lf); } }
  const um = new THREE.Mesh(new THREE.ConeGeometry(1.8, 0.8, 16), std('#e8342e')); um.position.set(3, 3, -1); um.castShadow = true; grp.add(um); grp.add(box(0.08, 3, 0.08, std('#eee'), 3, 1.5, -1));
}

function facadeTex(col, rows, cols, lit) { const c = cvs(256, 512), g = c.getContext('2d'); g.fillStyle = col; g.fillRect(0, 0, 256, 512); for (let i = 0; i < 1500; i++) { g.fillStyle = rnd() < .5 ? 'rgba(0,0,0,.05)' : 'rgba(255,255,255,.06)'; g.fillRect(rnd() * 256, rnd() * 512, 3, 3); }
  const cw = 256 / cols, rh = 512 / rows; for (let r = 0; r < rows; r++) for (let k = 0; k < cols; k++) { const on = lit && rnd() < 0.55; g.fillStyle = '#2a2a30'; g.fillRect(k * cw + cw * 0.18 - 3, r * rh + rh * 0.2 - 3, cw * 0.64 + 6, rh * 0.55 + 6); g.fillStyle = on ? '#ffd890' : (lit ? '#1a2238' : '#8ab8d8'); g.fillRect(k * cw + cw * 0.18, r * rh + rh * 0.2, cw * 0.64, rh * 0.55); if (!lit) { g.fillStyle = 'rgba(255,255,255,.35)'; g.fillRect(k * cw + cw * 0.2, r * rh + rh * 0.22, cw * 0.15, rh * 0.5); } }
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t; }
function concreteTex(base) { const c = cvs(256, 256), g = c.getContext('2d'); g.fillStyle = base; g.fillRect(0, 0, 256, 256); for (let i = 0; i < 3000; i++) { g.fillStyle = rnd() < .5 ? 'rgba(0,0,0,.07)' : 'rgba(255,255,255,.06)'; g.fillRect(rnd() * 256, rnd() * 256, 2 + rnd() * 3, 2 + rnd() * 3); } g.strokeStyle = 'rgba(0,0,0,.18)'; g.lineWidth = 2; g.strokeRect(0, 0, 256, 256); return c; }
function car(grp, x, z, col, rot = 0) { const g = new THREE.Group(); const m = std(col, { roughness: 0.35, metalness: 0.3 }); const b = new THREE.Mesh(new THREE.BoxGeometry(3.6, 0.8, 1.7), m); b.position.y = 0.7; b.castShadow = true; g.add(b); const cab = new THREE.Mesh(new THREE.BoxGeometry(2.0, 0.7, 1.55), m); cab.position.set(-0.2, 1.42, 0); cab.castShadow = true; g.add(cab);
  const gl = std('#2a3a50', { roughness: 0.1, metalness: 0.5 }); const w1 = new THREE.Mesh(new THREE.BoxGeometry(1.9, 0.55, 1.58), gl); w1.position.set(-0.2, 1.45, 0); g.add(w1); for (const [wx, wz] of [[-1.15, 0.85], [1.15, 0.85], [-1.15, -0.85], [1.15, -0.85]]) { const w = new THREE.Mesh(new THREE.CylinderGeometry(0.36, 0.36, 0.25, 16), std('#151515')); w.rotation.x = Math.PI / 2; w.position.set(wx, 0.36, wz); g.add(w); }
  const hl = new THREE.Mesh(new THREE.BoxGeometry(0.05, 0.18, 0.4), new THREE.MeshBasicMaterial({ color: '#fff6d0' })); hl.position.set(1.81, 0.8, 0.5); g.add(hl); const hl2 = hl.clone(); hl2.position.z = -0.5; g.add(hl2); g.position.set(x, 0, z); g.rotation.y = rot; grp.add(g); }
function cityStreet(grp, o, night, rain) {
  const ac = cvs(256, 256), g = ac.getContext('2d'); g.fillStyle = night ? '#2a2c32' : '#4a4c52'; g.fillRect(0, 0, 256, 256); for (let i = 0; i < 4000; i++) { g.fillStyle = rnd() < .5 ? 'rgba(0,0,0,.12)' : 'rgba(255,255,255,.06)'; g.fillRect(rnd() * 256, rnd() * 256, 2, 2); }
  const road = new THREE.Mesh(new THREE.PlaneGeometry(240, 30), new THREE.MeshStandardMaterial({ map: tex(ac, [40, 5]), roughness: rain ? 0.25 : 0.9, metalness: rain ? 0.3 : 0 })); road.rotation.x = -Math.PI / 2; road.position.z = 15; road.receiveShadow = true; grp.add(road);
  for (let i = -30; i < 30; i++) { const s = new THREE.Mesh(new THREE.PlaneGeometry(2.2, 0.22), new THREE.MeshBasicMaterial({ color: '#f2f2e8' })); s.rotation.x = -Math.PI / 2; s.position.set(i * 4, 0.01, 9); grp.add(s); }
  const sw = new THREE.Mesh(new THREE.BoxGeometry(240, 0.06, 4.2), new THREE.MeshStandardMaterial({ map: tex(concreteTex('#b8b4ac'), [60, 1]) })); sw.position.set(0, 0.03, -1.1); sw.receiveShadow = true; grp.add(sw);
  const cols = ['#e8c8a0', '#c8d8e8', '#e8a8a0', '#d8e8c0', '#f0e0b0', '#b8c8d8', '#e0b8d8'], shops = ['PADARIA', 'FARMÁCIA', 'MERCADO', 'LANCHES', 'BAZAR', 'AÇAÍ', 'SALÃO'], scol = ['#e8342e', '#2ab86a', '#2a6ac8', '#f0a020', '#8a4ad8', '#6a2a8a', '#e86a9a'];
  for (let i = -6; i <= 6; i++) { const w = 5.6, h = 9 + ((i * 7 + 20) % 4) * 3.2, x = i * 6; const k = (i + 14) % 7; const b = new THREE.Mesh(new THREE.BoxGeometry(w, h, 6), [std(cols[k]), std(cols[k]), std(cols[k]), std(cols[k]), new THREE.MeshStandardMaterial({ map: facadeTex(cols[k], Math.round(h / 3) - 1, 3, night), roughness: 0.9 }), std(cols[k])]); b.position.set(x, 3.2 + h / 2, -6.2); b.castShadow = true; b.receiveShadow = true; grp.add(b);
    const shop = box(w, 3.2, 6, std('#f4f0e8'), x, 1.6, -6.2); grp.add(shop); const win = new THREE.Mesh(new THREE.PlaneGeometry(w * 0.7, 2.0), new THREE.MeshBasicMaterial({ color: night ? '#ffe0a0' : '#a8d0e8' })); win.position.set(x + 0.4, 1.4, -3.18); grp.add(win); grp.add(box(1.0, 2.4, 0.08, std('#5a4030'), x - w * 0.38, 1.2, -3.17));
    const aw = new THREE.Mesh(new THREE.BoxGeometry(w, 0.12, 1.4), std(scol[k])); aw.position.set(x, 3.0, -2.5); aw.rotation.x = 0.25; aw.castShadow = true; grp.add(aw); const sg = new THREE.Mesh(new THREE.PlaneGeometry(w * 0.9, 0.75), new THREE.MeshBasicMaterial({ map: signTex(shops[k], scol[k], '#ffffff') })); sg.position.set(x, 3.7, -3.15); grp.add(sg); }
  for (let i = -5; i <= 5; i++) { const x = i * 8 + 3; grp.add(box(0.14, 5, 0.14, std('#4a4a50'), x, 2.5, 0.6)); grp.add(box(1.4, 0.1, 0.1, std('#4a4a50'), x - 0.6, 4.95, 0.6)); const lp = new THREE.Mesh(new THREE.SphereGeometry(0.22, 10, 8), new THREE.MeshBasicMaterial({ color: night ? '#ffe8a8' : '#f0f0e0' })); lp.position.set(x - 1.2, 4.85, 0.6); grp.add(lp); if (night) { const pl = new THREE.PointLight('#ffd890', 22, 12); pl.position.set(x - 1.2, 4.6, 0.6); grp.add(pl); } }
  for (let i = -4; i <= 4; i++) { const pot = box(0.9, 0.7, 0.9, std('#8a8a90'), i * 9 - 4, 0.6, -2.4); grp.add(pot); }
  const cc = ['#e8342e', '#2a6ac8', '#f2f2f2', '#2a2a30', '#f0c020']; for (let i = -4; i <= 4; i++) car(grp, i * 7.5 + 1.5, 2.2, cc[(i + 9) % 5]);
}
function cidaHouse(grp, o, night) {
      const hb = new THREE.Mesh(new THREE.BoxGeometry(6, 3.6, 5), new THREE.MeshStandardMaterial({ map: wallTex('#e8d0b0'), roughness: 1 })); hb.position.set(0, 1.8, -6); hb.castShadow = hb.receiveShadow = true; grp.add(hb);
      const shp = new THREE.Shape(); shp.moveTo(-2.9, 0); shp.lineTo(2.9, 0); shp.lineTo(0, 2.0); shp.closePath();
      const rg = new THREE.ExtrudeGeometry(shp, { depth: 6.6, bevelEnabled: false }); rg.translate(0, 0, -3.3); const rf = new THREE.Mesh(rg, std('#a8583a', { flatShading: true })); rf.rotation.y = Math.PI / 2; rf.position.set(0, 3.6, -6); rf.castShadow = true; rf.receiveShadow = true; grp.add(rf);
      for (const [x, f, r] of [[-1.8, 0.3, 0.38], [0.9, 0.55, 0.3], [2.1, 0.25, 0.34], [-0.4, 0.7, 0.26], [-2.6, 0.6, 0.22]]) { const h = new THREE.Mesh(new THREE.CircleGeometry(r, 9), new THREE.MeshBasicMaterial({ color: '#1a120e' })); h.position.set(x, 3.6 + 2.0 * f + 0.05, -6 + 2.9 * (1 - f) + 0.04); h.rotation.x = -0.967; grp.add(h); }
      grp.add(box(1.3, 2.4, 0.12, std('#5a7ab0'), -1.2, 1.2, -3.45)); grp.add(box(1.2, 1.0, 0.1, std('#ffffff'), 1.4, 2.0, -3.45)); grp.add(box(1.0, 0.8, 0.12, night ? new THREE.MeshBasicMaterial({ color: '#ffc870' }) : std('#9fd0f0'), 1.4, 2.0, -3.44));
      for (let i = 0; i < 10; i++) grp.add(box(0.3, 0.35, 0.3, std('#7a6a5a'), -3.6 + i * 0.25 * (i % 2 ? 1 : -1) * 0 + (i * 0.8 - 3.6), 0.17, -2.4));
    }
function periferia(grp, o, night) {
  cidaHouse(grp, o, night);
  const gr = new THREE.Mesh(new THREE.PlaneGeometry(240, 240), new THREE.MeshStandardMaterial({ map: tex(concreteTex('#9a968e'), [60, 60]), roughness: 1 })); gr.rotation.x = -Math.PI / 2; gr.receiveShadow = true; grp.add(gr);
  const cols = ['#e86a5a', '#5ab8d8', '#f0c040', '#7ac06a', '#e8a0c8', '#f0f0e8', '#c89a6a', '#8a7ad8'];
  const blk = (x, y, z, w, h, d, col, tank) => { const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), [std(col), std(col), std('#8a8a88'), std(col), new THREE.MeshStandardMaterial({ map: facadeTex(col, Math.max(1, Math.round(h / 2.6)), 2, night) }), std(col)]); m.position.set(x, y + h / 2, z); m.castShadow = m.receiveShadow = true; grp.add(m); if (tank) { const tk = new THREE.Mesh(new THREE.CylinderGeometry(0.55, 0.5, 0.8, 16), std('#2a6ac8')); tk.position.set(x + w * 0.25, y + h + 0.4, z - d * 0.2); tk.castShadow = true; grp.add(tk); } };
  for (const [x, w, h, k] of [[-5.4, 4.4, 3.4, 0], [-10, 4.2, 5.8, 1], [5.6, 4.6, 3.0, 2], [10.2, 4.0, 6.0, 3], [-14.4, 4.2, 3.4, 4], [14.6, 4.4, 4.2, 5]]) blk(x, 0, -6, w, h, 5, cols[k], true);
  for (let r = 1; r <= 3; r++) for (let i = -5; i <= 5; i++) blk(i * 4.4 + (r % 2) * 2, r * 3.2, -6 - r * 6, 4.0, 3 + ((i + r) % 3), 5, cols[(i + r * 3 + 16) % 8], (i + r) % 2 === 0);
  for (let r = 1; r <= 3; r++) { const wall = box(60, r * 3.2, 6, std('#7a7670'), 0, r * 1.6, -6 - r * 6 + 0.2); wall.castShadow = false; grp.add(wall); }
  const pm = std('#5a5048'); for (const x of [-3.2, 3.6, 12]) { grp.add(box(0.26, 8, 0.26, pm, x, 4, -2.6)); grp.add(box(1.8, 0.14, 0.14, pm, x, 7.6, -2.6)); }
  const wm = new THREE.LineBasicMaterial({ color: '#1a1a1a' }); for (let k = 0; k < 6; k++) { const pts = []; for (let i = 0; i <= 20; i++) { const x = -3.2 + i * (15.2 / 20); pts.push(new THREE.Vector3(x, 7.5 - k * 0.16 - Math.sin(i / 20 * Math.PI) * (0.5 + k * 0.1), -2.6 + (k % 3) * 0.1)); } grp.add(new THREE.Line(new THREE.BufferGeometry().setFromPoints(pts), wm)); }
  for (let i = 0; i < 6; i++) grp.add(box(0.8, 0.12, 2.2, std('#a8a49c'), -7.6, 0.06 + i * 0.5, -3 - i * 0.6));
}
function apartment(grp, o, night) {
  const wall = new THREE.MeshStandardMaterial({ map: wallTex('#d8ece4'), roughness: 1 }), wall2 = new THREE.MeshStandardMaterial({ map: wallTex('#f4e6d0'), roughness: 1 });
  const back = new THREE.Mesh(new THREE.PlaneGeometry(18, 9), wall); back.position.set(0, 4.5, -4.5); back.receiveShadow = true; grp.add(back);
  for (const s of [-1, 1]) { const w = new THREE.Mesh(new THREE.PlaneGeometry(16, 9), wall2); w.position.set(s * 7, 4.5, 3); w.rotation.y = -s * Math.PI / 2; w.receiveShadow = true; grp.add(w); }
  const fc = cvs(256, 256), g = fc.getContext('2d'); g.fillStyle = '#c8b090'; g.fillRect(0, 0, 256, 256); for (let y = 0; y < 8; y++) for (let x = 0; x < 2; x++) { g.fillStyle = `hsl(32,30%,${58 + rnd() * 10}%)`; g.fillRect(x * 128 + (y % 2) * 64, y * 32, 126, 30); }
  const fl = new THREE.Mesh(new THREE.PlaneGeometry(18, 18), new THREE.MeshStandardMaterial({ map: tex(fc, [4, 4]), roughness: 0.6 })); fl.rotation.x = -Math.PI / 2; fl.receiveShadow = true; grp.add(fl);
  const ceil = new THREE.Mesh(new THREE.PlaneGeometry(18, 18), std('#f4f4f0')); ceil.rotation.x = Math.PI / 2; ceil.position.y = 7.5; grp.add(ceil);
  const sk = cvs(512, 256), s2 = sk.getContext('2d'), gr2 = s2.createLinearGradient(0, 0, 0, 256); if (night) { gr2.addColorStop(0, '#0a1230'); gr2.addColorStop(1, '#3a3a6a'); } else { gr2.addColorStop(0, '#6ab0e8'); gr2.addColorStop(1, '#d8ecf8'); } s2.fillStyle = gr2; s2.fillRect(0, 0, 512, 256);
  for (let i = 0; i < 18; i++) { const bw = 20 + rnd() * 30, bh = 60 + rnd() * 150, bx = i * 30 - 10; s2.fillStyle = night ? '#141828' : '#8a98b0'; s2.fillRect(bx, 256 - bh, bw, bh); for (let y = 256 - bh + 6; y < 250; y += 10) for (let x = bx + 4; x < bx + bw - 4; x += 8) if (rnd() < (night ? 0.4 : 0.3)) { s2.fillStyle = night ? '#ffd890' : '#c8dcf0'; s2.fillRect(x, y, 4, 5); } }
  const skT = new THREE.CanvasTexture(sk); skT.colorSpace = THREE.SRGBColorSpace; const wn = new THREE.Mesh(new THREE.PlaneGeometry(5.6, 3.4), new THREE.MeshBasicMaterial({ map: skT })); wn.position.set(-2.2, 4.3, -4.45); grp.add(wn);
  const fm = std('#2a2a30'); grp.add(box(5.9, 0.15, 0.15, fm, -2.2, 6.05, -4.4), box(5.9, 0.15, 0.15, fm, -2.2, 2.55, -4.4), box(0.15, 3.6, 0.15, fm, -5.1, 4.3, -4.4), box(0.15, 3.6, 0.15, fm, 0.7, 4.3, -4.4), box(0.08, 3.4, 0.1, fm, -2.2, 4.3, -4.4));
  const sofa = std('#3a6ab8'); grp.add(box(4.2, 0.8, 1.6, sofa, -2.4, 0.6, -3.4), box(4.2, 1.3, 0.4, sofa, -2.4, 1.45, -4.1), box(0.4, 1.1, 1.6, sofa, -4.4, 0.95, -3.4), box(0.4, 1.1, 1.6, sofa, -0.4, 0.95, -3.4));
  for (const x of [-3.4, -1.4]) grp.add(box(0.9, 0.7, 0.3, std(x < -2 ? '#f0c040' : '#e86a5a'), x, 1.3, -3.8));
  grp.add(box(2.6, 0.9, 0.9, std('#5a4030'), 3.6, 0.45, -3.9)); grp.add(box(2.4, 1.4, 0.1, std('#111'), 3.6, 1.95, -4.2)); const tv = new THREE.Mesh(new THREE.PlaneGeometry(2.2, 1.2), new THREE.MeshBasicMaterial({ color: night ? '#3a5ab8' : '#4a8ad8' })); tv.position.set(3.6, 1.95, -4.14); grp.add(tv);
  bush(grp, 5.6, 1.4, -3.6, 0.6, 0.8, 350); grp.add(box(0.7, 0.8, 0.7, std('#c86a3a'), 5.6, 0.4, -3.6));
  grp.add(box(1.6, 3.2, 0.6, std('#8a6a4a'), 5.9, 1.6, -1.6)); for (let k = 0; k < 4; k++) for (let j = 0; j < 5; j++) grp.add(box(0.18, 0.5, 0.4, std(['#e8342e', '#2a6ac8', '#f0c040', '#2ab86a'][(k + j) % 4]), 5.3 + j * 0.24, 0.6 + k * 0.78, -1.6));
  const rug = new THREE.Mesh(new THREE.CircleGeometry(2.0, 32), std('#e8d8b0')); rug.rotation.x = -Math.PI / 2; rug.position.set(0, 0.01, -0.8); grp.add(rug);
  const lamp = new THREE.PointLight(night ? '#ffc070' : '#fff4e0', night ? 34 : 26, 20); lamp.position.set(0.5, 6, 1); grp.add(lamp);
}
function callcenter(grp, o) {
  const wall = new THREE.MeshStandardMaterial({ map: wallTex('#dce8f8'), roughness: 1 });
  const back = new THREE.Mesh(new THREE.PlaneGeometry(26, 9), wall); back.position.set(0, 4.5, -7); grp.add(back); for (const s of [-1, 1]) { const w = new THREE.Mesh(new THREE.PlaneGeometry(20, 9), wall); w.position.set(s * 11, 4.5, 2); w.rotation.y = -s * Math.PI / 2; grp.add(w); }
  const fl = new THREE.Mesh(new THREE.PlaneGeometry(26, 26), std('#5a6a8a')); fl.rotation.x = -Math.PI / 2; fl.receiveShadow = true; grp.add(fl); const ceil = new THREE.Mesh(new THREE.PlaneGeometry(26, 26), std('#f4f4f4')); ceil.rotation.x = Math.PI / 2; ceil.position.y = 7.5; grp.add(ceil);
  const lg = new THREE.Mesh(new THREE.PlaneGeometry(6, 1.5), new THREE.MeshBasicMaterial({ map: signTex('BANCO +', '#0a3a8a', '#ffd23a') })); lg.position.set(0, 5.4, -6.95); grp.add(lg); grp.add(box(26, 0.6, 0.1, std('#0a3a8a'), 0, 3.4, -6.9));
  for (let r = 0; r < 3; r++) for (let i = -3; i <= 3; i++) { if (r === 0 && i === 0) continue; const x = i * 2.8, z = -5.6 + r * 2.2; grp.add(box(2.5, 0.1, 1.0, std('#e8e8ec'), x, 1.5, z), box(2.5, 1.0, 0.08, std('#3a6ad8'), x, 2.0, z - 0.5), box(0.08, 1.0, 1.0, std('#3a6ad8'), x - 1.25, 2.0, z)); const sc = new THREE.Mesh(new THREE.PlaneGeometry(0.8, 0.5), new THREE.MeshBasicMaterial({ color: '#9ad0ff' })); sc.position.set(x, 1.95, z - 0.4); grp.add(sc); }
  for (let i = -2; i <= 2; i++) { const p = new THREE.Mesh(new THREE.PlaneGeometry(3.6, 0.4), new THREE.MeshBasicMaterial({ color: '#ffffff' })); p.rotation.x = Math.PI / 2; p.position.set(i * 4.5, 7.45, -2.5); grp.add(p); }
  const lamp = new THREE.PointLight('#ffffff', 40, 26); lamp.position.set(0, 6.8, 0); grp.add(lamp);
}

function roomShell(grp, wallCol, floorMat, w = 18, d = 18, h = 7.5, ceilCol = '#f0f0f0') {
  const wall = new THREE.MeshStandardMaterial({ map: wallTex(wallCol), roughness: 1 });
  const back = new THREE.Mesh(new THREE.PlaneGeometry(w, 9), wall); back.position.set(0, 4.5, -4.5); back.receiveShadow = true; grp.add(back);
  for (const s of [-1, 1]) { const ww = new THREE.Mesh(new THREE.PlaneGeometry(d, 9), wall); ww.position.set(s * w / 2.6, 4.5, 3); ww.rotation.y = -s * Math.PI / 2; ww.receiveShadow = true; grp.add(ww); }
  const fl = new THREE.Mesh(new THREE.PlaneGeometry(w, d), floorMat); fl.rotation.x = -Math.PI / 2; fl.receiveShadow = true; grp.add(fl);
  const ce = new THREE.Mesh(new THREE.PlaneGeometry(w, d), std(ceilCol)); ce.rotation.x = Math.PI / 2; ce.position.y = h; grp.add(ce);
}
const glow = (col) => new THREE.MeshBasicMaterial({ color: col });
function gamerRoom(grp, o) {
  roomShell(grp, '#3a3450', std('#2a2a34'), 18, 18, 7.5, '#2a2638');
  for (const [y, c] of [[6.8, '#a04aff'], [0.3, '#2ad8ff']]) grp.add(box(14, 0.08, 0.08, glow(c), 0, y, -4.4));
  grp.add(box(4.4, 0.15, 1.6, std('#1a1a20'), 1.2, 1.9, -3.6)); for (const x of [-0.8, 3.2]) grp.add(box(0.15, 1.9, 1.4, std('#1a1a20'), x, 0.95, -3.6));
  for (const [x, r] of [[0.2, 0.25], [1.5, 0], [2.8, -0.25]]) { const m = box(1.3, 0.8, 0.08, std('#111'), x, 2.85, -4.05); m.rotation.y = r; grp.add(m); const sc = new THREE.Mesh(new THREE.PlaneGeometry(1.2, 0.7), glow(['#ff4a8a', '#4ad8ff', '#8aff4a'][Math.round(x) % 3 < 0 ? 0 : Math.round(x) % 3])); sc.position.set(x, 2.85, -4.0); sc.rotation.y = r; grp.add(sc); }
  grp.add(box(0.7, 1.4, 0.8, std('#222'), 3.6, 0.7, -3.4)); grp.add(box(0.5, 1.2, 0.05, glow('#a04aff'), 3.6, 0.7, -2.98));
  const ch = std('#e8342e'); grp.add(box(1.2, 0.3, 1.2, ch, 1.3, 1.1, -2.2), box(1.2, 1.8, 0.3, ch, 1.3, 2.1, -1.65));
  for (const [x, t, c] of [[-3.6, 'GG', '#a04aff'], [-1.4, 'LVL UP', '#2ad8ff']]) { const p = new THREE.Mesh(new THREE.PlaneGeometry(1.8, 1.0), new THREE.MeshBasicMaterial({ map: signTex(t, '#141018', c) })); p.position.set(x, 4.8, -4.44); grp.add(p); }
  grp.add(box(3.6, 0.7, 2.4, std('#4a4a6a'), -4.0, 0.35, -3.0)); grp.add(box(3.6, 0.3, 2.4, std('#6a6a9a'), -4.0, 0.85, -3.0));
  for (let i = 0; i < 6; i++) { const bx = box(0.5, 0.4, 0.5, std(['#e8342e', '#f0c040', '#2ab86a'][i % 3]), -1.6 + (i % 3) * 0.55, 0.2 + Math.floor(i / 3) * 0.4, -1.0); grp.add(bx); }
  const l1 = new THREE.PointLight('#a04aff', 30, 14); l1.position.set(-2, 5, 0); grp.add(l1); const l2 = new THREE.PointLight('#2ad8ff', 26, 14); l2.position.set(3, 3, -1); grp.add(l2);
}
function gameStore(grp, o) {
  roomShell(grp, '#1a2a4a', std('#3a3a48'), 20, 20, 7.5, '#202028');
  const sg = new THREE.Mesh(new THREE.PlaneGeometry(6, 1.4), new THREE.MeshBasicMaterial({ map: signTex('GAME ZONE', '#0a0a14', '#3aff8a') })); sg.position.set(0, 6.0, -4.44); grp.add(sg);
  const cc = ['#e8342e', '#2a6ac8', '#2ab86a', '#f0c040', '#a04aff', '#ff6a2a'];
  for (const sx of [-4.6, -1.6, 1.6, 4.6]) { grp.add(box(2.8, 4.4, 0.8, std('#e8e8ec'), sx, 2.2, -4.0)); for (let r = 0; r < 4; r++) { grp.add(box(2.7, 0.08, 0.7, std('#c8c8d0'), sx, 0.6 + r * 1.1, -3.85)); for (let k = 0; k < 7; k++) grp.add(box(0.3, 0.5, 0.12, std(cc[(k + r + Math.round(sx)) % 6 < 0 ? 0 : (k + r + Math.round(sx + 10)) % 6]), sx - 1.1 + k * 0.36, 0.92 + r * 1.1, -3.6)); } }
  grp.add(box(5, 1.3, 1.2, std('#2a2a3a'), 3.4, 0.65, -1.4)); grp.add(box(5, 0.1, 1.3, glow('#3aff8a'), 3.4, 1.32, -1.4));
  const tv = new THREE.Mesh(new THREE.PlaneGeometry(2.6, 1.5), glow('#4a8aff')); tv.position.set(-6.0, 3.4, -2.0); tv.rotation.y = Math.PI / 2.6; grp.add(tv);
  const l1 = new THREE.PointLight('#ffffff', 40, 20); l1.position.set(0, 6.5, 0); grp.add(l1); const l2 = new THREE.PointLight('#3aff8a', 14, 10); l2.position.set(0, 5.5, -3.6); grp.add(l2);
}
function mall(grp, o) {
  const fc = cvs(256, 256), g = fc.getContext('2d'); g.fillStyle = '#e8e4dc'; g.fillRect(0, 0, 256, 256); g.strokeStyle = 'rgba(0,0,0,.12)'; g.lineWidth = 2; g.strokeRect(0, 0, 128, 128); g.strokeRect(128, 128, 128, 128); g.strokeRect(128, 0, 128, 128); g.strokeRect(0, 128, 128, 128);
  roomShell(grp, '#f4f0ea', new THREE.MeshStandardMaterial({ map: tex(fc, [8, 8]), roughness: 0.15, metalness: 0.2 }), 30, 24, 9, '#ffffff');
  const names = ['MODA', 'JOIAS', 'TECH', 'PRESENTES', 'CAFÉ'], cols = ['#e86a9a', '#d8a83a', '#2a6ac8', '#e8342e', '#7a4a2a'];
  for (let i = 0; i < 5; i++) { const x = -9.6 + i * 4.8; grp.add(box(4.6, 4.2, 0.15, std('#ffffff'), x, 2.1, -4.4)); const gl = new THREE.Mesh(new THREE.PlaneGeometry(3.8, 3.0), new THREE.MeshStandardMaterial({ color: '#cfe6f4', roughness: 0.05, metalness: 0.4 })); gl.position.set(x, 1.6, -4.3); grp.add(gl);
    const sg = new THREE.Mesh(new THREE.PlaneGeometry(3.8, 0.8), new THREE.MeshBasicMaterial({ map: signTex(names[i], cols[i], '#ffffff') })); sg.position.set(x, 3.7, -4.28); grp.add(sg); for (let k = 0; k < 3; k++) grp.add(box(0.5, 1.2 + (k % 2) * 0.3, 0.3, std(cols[(i + k) % 5]), x - 1 + k, 0.7, -4.6)); }
  grp.add(box(30, 0.3, 3, std('#e8e4dc'), 0, 4.6, -3.2)); grp.add(box(30, 0.8, 0.1, std('#b8d8e8', { roughness: 0.05, metalness: 0.5 }), 0, 5.2, -1.75));
  for (const x of [-7, 7]) { bush(grp, x, 1.2, -1.0, 0.7, 0.8, 400); grp.add(box(1.0, 0.6, 1.0, std('#f2f2f2'), x, 0.3, -1.0)); }
  const l = new THREE.PointLight('#ffffff', 50, 30); l.position.set(0, 8, 1); grp.add(l);
}
function busStation(grp, o) {
  roomShell(grp, '#e8eef4', std('#8a96a4'), 26, 22, 9, '#ffffff');
  const win = new THREE.Mesh(new THREE.PlaneGeometry(16, 4.2), new THREE.MeshBasicMaterial({ map: skyTex(false) })); win.position.set(0, 4.0, -4.44); grp.add(win); for (let i = -4; i <= 4; i++) grp.add(box(0.15, 4.4, 0.15, std('#3a3a44'), i * 2, 4.0, -4.38));
  const bb = new THREE.Group(); const body = box(9, 2.6, 2.4, std('#2a8ad8'), 0, 1.6, 0); bb.add(body); bb.add(box(9.02, 0.9, 2.42, std('#1a2a3a', { roughness: 0.1 }), 0, 2.2, 0)); bb.position.set(-1, 1.8, -9); grp.add(bb);
  const bd = new THREE.Mesh(new THREE.PlaneGeometry(4.4, 2.2), new THREE.MeshBasicMaterial({ map: (() => { const c = cvs(512, 256), g = c.getContext('2d'); g.fillStyle = '#101018'; g.fillRect(0, 0, 512, 256); g.font = '800 34px monospace'; g.fillStyle = '#ffd23a'; g.fillText('PARTIDAS', 20, 44); [['08:15', 'SÃO PAULO'], ['09:40', 'CAMPINAS'], ['10:05', 'MINAS GERAIS'], ['11:30', 'CURITIBA']].forEach((r, i) => { g.fillStyle = i === 2 ? '#3aff8a' : '#ffffff'; g.fillText(r[0] + '  ' + r[1], 20, 100 + i * 40); }); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t; })() }));
  bd.position.set(4.6, 6.6, -4.4); grp.add(bd);
  for (const x of [-4, 0, 4]) { grp.add(box(3, 0.15, 0.8, std('#e8a040'), x, 0.9, -2.4), box(3, 0.8, 0.12, std('#e8a040'), x, 1.35, -2.8)); for (const lx of [-1.3, 1.3]) grp.add(box(0.1, 0.9, 0.1, std('#444'), x + lx, 0.45, -2.4)); }
  const l = new THREE.PointLight('#ffffff', 40, 26); l.position.set(0, 7.5, 1); grp.add(l);
}

function stringLights(grp, x0, x1, y, z, n, cols) { for (let i = 0; i < n; i++) { const x = x0 + (x1 - x0) * i / (n - 1), sag = Math.sin(i / (n - 1) * Math.PI) * 0.6; const b = new THREE.Mesh(new THREE.SphereGeometry(0.1, 8, 6), glow(cols[i % cols.length])); b.position.set(x, y - sag, z); grp.add(b); } }
function rooftop(grp, o) {
  const fl = new THREE.Mesh(new THREE.PlaneGeometry(30, 30), new THREE.MeshStandardMaterial({ map: tex(concreteTex('#7a6a5a'), [10, 10]) })); fl.rotation.x = -Math.PI / 2; fl.receiveShadow = true; grp.add(fl);
  grp.add(box(20, 1.1, 0.3, std('#5a4a3a'), 0, 0.55, -4.2)); for (let i = -9; i <= 9; i++) grp.add(box(0.1, 0.6, 0.1, std('#888'), i, 1.4, -4.2)); grp.add(box(20, 0.08, 0.08, std('#888'), 0, 1.7, -4.2));
  for (let i = 0; i < 26; i++) { const h = 6 + (i * 37 % 20), w = 3 + (i % 3); const b = new THREE.Mesh(new THREE.BoxGeometry(w, h, 3), new THREE.MeshStandardMaterial({ map: facadeTex('#2a2a3a', Math.round(h / 2), 3, true) })); b.position.set(-32 + i * 2.6, h / 2 - 8, -30 - (i % 4) * 5); grp.add(b); }
  stringLights(grp, -8, 8, 4.4, -3.6, 26, ['#ffd23a', '#ff6a8a', '#6ad8ff', '#8aff6a']); stringLights(grp, -8, 8, 4.6, -0.5, 26, ['#ffb03a', '#ff6af0', '#6aff9a']);
  for (const x of [-7, 7]) grp.add(box(0.12, 4.8, 0.12, std('#333'), x, 2.4, -3.6));
  grp.add(box(3.2, 0.6, 1.2, std('#e8a040'), -3.5, 0.3, -2.8), box(3.2, 0.8, 0.3, std('#e8a040'), -3.5, 0.9, -3.3)); grp.add(box(0.9, 1.6, 0.9, std('#1a1a1a'), 4.6, 0.8, -3.0)); const sp = new THREE.Mesh(new THREE.CircleGeometry(0.3, 16), glow('#a04aff')); sp.position.set(4.6, 1.1, -2.54); grp.add(sp);
  grp.add(box(1.4, 1.0, 0.8, std('#3a8ad8'), 2.2, 0.5, -3.2));
  const l1 = new THREE.PointLight('#ffb070', 30, 18); l1.position.set(0, 4, -1); grp.add(l1); const l2 = new THREE.PointLight('#a04aff', 16, 12); l2.position.set(4, 2, -2); grp.add(l2);
}
function diningRoom(grp, o) {
  const wp = cvs(256, 256), g = wp.getContext('2d'); g.fillStyle = '#e8d4b0'; g.fillRect(0, 0, 256, 256); g.fillStyle = 'rgba(160,90,60,.25)'; for (let y = 0; y < 4; y++) for (let x = 0; x < 4; x++) { g.beginPath(); g.arc(x * 64 + 32 + (y % 2) * 32, y * 64 + 32, 12, 0, 7); g.fill(); }
  const wall = new THREE.MeshStandardMaterial({ map: tex(wp, [6, 3]) }); const back = new THREE.Mesh(new THREE.PlaneGeometry(20, 9), wall); back.position.set(0, 4.5, -4.5); grp.add(back); for (const s of [-1, 1]) { const w = new THREE.Mesh(new THREE.PlaneGeometry(18, 9), wall); w.position.set(s * 8, 4.5, 3); w.rotation.y = -s * Math.PI / 2; grp.add(w); }
  const fl = new THREE.Mesh(new THREE.PlaneGeometry(20, 20), new THREE.MeshStandardMaterial({ map: woodTex(), roughness: 0.6 })); fl.rotation.x = -Math.PI / 2; fl.receiveShadow = true; grp.add(fl); const ce = new THREE.Mesh(new THREE.PlaneGeometry(20, 20), std('#f4ece0')); ce.rotation.x = Math.PI / 2; ce.position.y = 7.5; grp.add(ce);
  grp.add(box(20, 1.2, 0.1, std('#8a5a3a'), 0, 0.6, -4.42));
  for (const [x, y, c] of [[-4, 4.6, '#c8a070'], [-2.2, 5.2, '#a87a50'], [2.4, 4.8, '#c8a070'], [4.2, 4.3, '#a87a50']]) { grp.add(box(1.2, 1.0, 0.08, std(c), x, y, -4.4)); const ph = new THREE.Mesh(new THREE.PlaneGeometry(0.9, 0.7), glow('#e8e0d0')); ph.position.set(x, y, -4.35); grp.add(ph); }
  grp.add(box(2.6, 2.4, 0.9, std('#6a4028'), 5.6, 1.2, -3.9)); for (let k = 0; k < 4; k++) grp.add(box(0.5, 0.6, 0.1, std('#f2f2f2'), 4.9 + k * 0.45, 2.0, -3.42));
  const ch = new THREE.Group(); ch.add(box(0.04, 1.2, 0.04, std('#333'), 0, 6.9, 0)); for (let k = 0; k < 6; k++) { const a = k / 6 * 6.28; const b = new THREE.Mesh(new THREE.SphereGeometry(0.18, 10, 8), glow('#fff0c0')); b.position.set(Math.cos(a) * 0.7, 6.2, Math.sin(a) * 0.7); ch.add(b); } ch.position.set(0, 0, -1); grp.add(ch);
  const l = new THREE.PointLight('#ffd8a0', 40, 18); l.position.set(0, 5.8, -1); grp.add(l);
}
function coworking(grp, o) {
  roomShell(grp, '#f4f4f0', std('#c8b8a0'), 22, 20, 7.5, '#ffffff');
  for (const [x, w, c] of [[-6, 4, '#2ab86a'], [0, 4, '#f0c040'], [6, 4, '#3a8ad8']]) grp.add(box(w, 9, 0.1, std(c), x, 4.5, -4.42));
  const bn = new THREE.Mesh(new THREE.PlaneGeometry(5, 1.2), new THREE.MeshBasicMaterial({ map: signTex('SEGUNDA', '#141010', '#ffd23a') })); bn.position.set(0, 5.6, -4.35); grp.add(bn);
  for (const x of [-5, 5]) { grp.add(box(3.4, 0.12, 1.4, std('#f2f2f2'), x, 1.5, -3.4)); grp.add(box(0.1, 1.5, 1.2, std('#666'), x - 1.6, 0.75, -3.4), box(0.1, 1.5, 1.2, std('#666'), x + 1.6, 0.75, -3.4)); for (const dx of [-0.8, 0.8]) { grp.add(box(0.9, 0.6, 0.06, std('#111'), x + dx, 2.0, -3.8)); const sc = new THREE.Mesh(new THREE.PlaneGeometry(0.82, 0.5), glow('#9ad0ff')); sc.position.set(x + dx, 2.0, -3.76); grp.add(sc); } }
  for (const [x, c] of [[-2, '#e8342e'], [2.2, '#a04aff']]) { const bb = new THREE.Mesh(new THREE.SphereGeometry(0.8, 16, 12), std(c)); bb.scale.y = 0.6; bb.position.set(x, 0.45, -3.2); bb.castShadow = true; grp.add(bb); }
  bush(grp, 0, 1.4, -3.8, 0.6, 0.9, 350); grp.add(box(0.8, 0.7, 0.8, std('#e8e0d0'), 0, 0.35, -3.8));
  const l = new THREE.PointLight('#ffffff', 40, 24); l.position.set(0, 6.8, 0); grp.add(l);
}
function bathroom(grp, o) {
  const tt = cvs(256, 256), g = tt.getContext('2d'); g.fillStyle = '#d8eef0'; g.fillRect(0, 0, 256, 256); g.strokeStyle = '#ffffff'; g.lineWidth = 4; for (let k = 0; k <= 8; k++) { g.beginPath(); g.moveTo(k * 32, 0); g.lineTo(k * 32, 256); g.moveTo(0, k * 32); g.lineTo(256, k * 32); g.stroke(); }
  const wall = new THREE.MeshStandardMaterial({ map: tex(tt, [6, 3]), roughness: 0.3 }); const back = new THREE.Mesh(new THREE.PlaneGeometry(14, 9), wall); back.position.set(0, 4.5, -4.5); grp.add(back); for (const s of [-1, 1]) { const w = new THREE.Mesh(new THREE.PlaneGeometry(14, 9), wall); w.position.set(s * 6, 4.5, 3); w.rotation.y = -s * Math.PI / 2; grp.add(w); }
  const fl = new THREE.Mesh(new THREE.PlaneGeometry(14, 14), std('#e8e8ec')); fl.rotation.x = -Math.PI / 2; fl.receiveShadow = true; grp.add(fl); const ce = new THREE.Mesh(new THREE.PlaneGeometry(14, 14), std('#ffffff')); ce.rotation.x = Math.PI / 2; ce.position.y = 7.5; grp.add(ce);
  grp.add(box(3.0, 0.2, 1.0, std('#f4f4f4'), 0, 1.8, -4.0), box(2.6, 1.6, 0.9, std('#a87a50'), 0, 0.85, -4.0)); grp.add(box(3.2, 3.0, 0.08, std('#c8c8d0', { metalness: 0.6 }), 0, 4.0, -4.42)); const mir = new THREE.Mesh(new THREE.PlaneGeometry(3.0, 2.8), new THREE.MeshStandardMaterial({ color: '#cfe4ee', roughness: 0.05, metalness: 0.8 })); mir.position.set(0, 4.0, -4.36); grp.add(mir);
  grp.add(box(0.2, 0.5, 0.2, std('#ccc', { metalness: 0.8 }), 0, 2.1, -4.3)); for (let k = 0; k < 3; k++) grp.add(box(0.25, 0.5, 0.25, std(['#e86a9a', '#3a8ad8', '#f0c040'][k]), 0.9 + k * 0.35, 2.15, -4.1));
  grp.add(box(0.08, 3, 2.4, std('#ffffff', { transparent: true, opacity: 0.4 }), -3.6, 1.5, -3.2));
  const l = new THREE.PointLight('#ffffff', 30, 16); l.position.set(0, 6.5, 0); grp.add(l);
}
function girlRoom(grp, o) {
  roomShell(grp, '#f4d8e4', new THREE.MeshStandardMaterial({ map: woodTex(), roughness: 0.6 }), 18, 18, 7.5, '#fff8f8');
  const wn = new THREE.Mesh(new THREE.PlaneGeometry(2.6, 2.4), new THREE.MeshBasicMaterial({ map: skyTex(false) })); wn.position.set(-3.2, 4.2, -4.45); grp.add(wn); grp.add(box(2.9, 0.15, 0.15, std('#fff'), -3.2, 5.45, -4.4), box(2.9, 0.15, 0.15, std('#fff'), -3.2, 2.95, -4.4));
  grp.add(box(3.6, 0.6, 2.4, std('#f0f0f0'), 3.4, 0.5, -3.2), box(3.6, 1.2, 0.2, std('#d8a0c0'), 3.4, 1.2, -4.35)); grp.add(box(1.2, 0.3, 0.6, std('#ffffff'), 2.4, 0.95, -3.9));
  stringLights(grp, -5, 5, 6.6, -4.3, 20, ['#fff0b0']); for (let i = 0; i < 5; i++) { const ph = new THREE.Mesh(new THREE.PlaneGeometry(0.5, 0.6), glow(['#e8e0d0', '#f0d8c8'][i % 2])); ph.position.set(-1.2 + i * 0.7, 5.6 - (i % 2) * 0.2, -4.4); grp.add(ph); }
  grp.add(box(1.6, 1.4, 0.8, std('#f2f2f2'), -0.2, 0.7, -4.0)); bush(grp, -5.2, 1.3, -3.8, 0.5, 0.7, 300);
  const l = new THREE.PointLight('#fff0e8', 30, 18); l.position.set(0, 6.2, 0.5); grp.add(l);
}

function brickTex() { const c = cvs(256, 256), g = c.getContext('2d'); g.fillStyle = '#d8d0c8'; g.fillRect(0, 0, 256, 256); for (let y = 0; y < 16; y++) for (let x = 0; x < 5; x++) { g.fillStyle = `hsl(${10 + rnd() * 10},${45 + rnd() * 15}%,${36 + rnd() * 10}%)`; g.fillRect(x * 56 + (y % 2) * 28 - 28, y * 16 + 2, 52, 13); } return tex(c, [6, 3]); }
function loft(grp, o) {
  const bw = new THREE.MeshStandardMaterial({ map: brickTex(), roughness: 1 }); const back = new THREE.Mesh(new THREE.PlaneGeometry(18, 9), bw); back.position.set(0, 4.5, -4.5); back.receiveShadow = true; grp.add(back);
  for (const s of [-1, 1]) { const w = new THREE.Mesh(new THREE.PlaneGeometry(16, 9), std('#3a3a44')); w.position.set(s * 7, 4.5, 3); w.rotation.y = -s * Math.PI / 2; grp.add(w); }
  const fl = new THREE.Mesh(new THREE.PlaneGeometry(18, 18), std('#4a3a30', { roughness: 0.5 })); fl.rotation.x = -Math.PI / 2; fl.receiveShadow = true; grp.add(fl); const ce = new THREE.Mesh(new THREE.PlaneGeometry(18, 18), std('#222')); ce.rotation.x = Math.PI / 2; ce.position.y = 7.5; grp.add(ce);
  const so = std('#6a4a8a'); grp.add(box(4.6, 0.8, 1.7, so, 0.6, 0.6, -3.4), box(4.6, 1.4, 0.4, so, 0.6, 1.5, -4.1), box(0.4, 1.1, 1.7, so, -1.6, 0.95, -3.4), box(0.4, 1.1, 1.7, so, 2.8, 0.95, -3.4)); grp.add(box(0.9, 0.7, 0.3, std('#e8c040'), -0.6, 1.35, -3.8));
  grp.add(box(0.08, 4.2, 0.08, std('#222'), -3.6, 2.1, -3.6)); const sh = new THREE.Mesh(new THREE.ConeGeometry(0.6, 0.8, 16, 1, true), std('#e8d8b0', { side: THREE.DoubleSide })); sh.position.set(-3.6, 4.3, -3.6); grp.add(sh); const lb = new THREE.Mesh(new THREE.SphereGeometry(0.2, 10, 8), glow('#ffe0a0')); lb.position.set(-3.6, 4.1, -3.6); grp.add(lb);
  bush(grp, 4.8, 1.6, -3.6, 0.7, 1.0, 400); grp.add(box(0.8, 0.9, 0.8, std('#2a2a2a'), 4.8, 0.45, -3.6));
  for (const [x, y, c] of [[-1.0, 4.6, '#ff6a4a'], [2.4, 4.9, '#4ab8ff']]) { const fr = box(1.6, 1.1, 0.08, std('#111'), x, y, -4.42); grp.add(fr); const p = new THREE.Mesh(new THREE.PlaneGeometry(1.4, 0.9), glow(c)); p.position.set(x, y, -4.37); grp.add(p); }
  const l = new THREE.PointLight('#ffb060', 34, 14); l.position.set(-3.4, 4, -2.8); grp.add(l); const l2 = new THREE.PointLight('#6a7aff', 14, 16); l2.position.set(3, 5, 2); grp.add(l2);
}
function boteco(grp, o) {
  const tt = cvs(256, 256), g = tt.getContext('2d'); g.fillStyle = '#ffffff'; g.fillRect(0, 0, 256, 256); g.fillStyle = '#2a8a5a'; for (let y = 0; y < 8; y++) for (let x = 0; x < 8; x++) if ((x + y) % 2) g.fillRect(x * 32, y * 32, 32, 32);
  const wall = new THREE.MeshStandardMaterial({ map: wallTex('#f2e0a8') }); const back = new THREE.Mesh(new THREE.PlaneGeometry(20, 9), wall); back.position.set(0, 4.5, -4.5); grp.add(back); for (const s of [-1, 1]) { const w = new THREE.Mesh(new THREE.PlaneGeometry(18, 9), wall); w.position.set(s * 8, 4.5, 3); w.rotation.y = -s * Math.PI / 2; grp.add(w); }
  grp.add(box(20, 1.6, 0.06, new THREE.MeshStandardMaterial({ map: tex(tt, [10, 1]) }), 0, 0.8, -4.45));
  const fl = new THREE.Mesh(new THREE.PlaneGeometry(20, 20), std('#a8603a')); fl.rotation.x = -Math.PI / 2; fl.receiveShadow = true; grp.add(fl); const ce = new THREE.Mesh(new THREE.PlaneGeometry(20, 20), std('#e8e0d0')); ce.rotation.x = Math.PI / 2; ce.position.y = 7.5; grp.add(ce);
  grp.add(box(7, 0.15, 0.6, std('#6a4020'), -2, 3.4, -4.2), box(7, 0.15, 0.6, std('#6a4020'), -2, 4.6, -4.2)); for (let i = 0; i < 16; i++) { const bt = new THREE.Mesh(new THREE.CylinderGeometry(0.1, 0.12, 0.6, 8), std(['#2a6a2a', '#8a4a1a', '#d8c8a0', '#3a3a8a'][i % 4], { roughness: 0.2 })); bt.position.set(-5.2 + (i % 8) * 0.8, 3.8 + Math.floor(i / 8) * 1.2, -4.1); grp.add(bt); }
  grp.add(box(2.6, 1.5, 0.1, std('#111'), 4.2, 4.4, -4.4)); const tv = new THREE.Mesh(new THREE.PlaneGeometry(2.4, 1.3), glow('#3ab84a')); tv.position.set(4.2, 4.4, -4.34); grp.add(tv);
  const sg = new THREE.Mesh(new THREE.PlaneGeometry(4, 0.9), new THREE.MeshBasicMaterial({ map: signTex('BAR DO ZÉ', '#c8282a', '#ffffff') })); sg.position.set(-2, 5.9, -4.4); grp.add(sg);
  grp.add(box(10, 1.4, 1.0, std('#8a5a2a'), -1, 0.7, -3.2), box(10.2, 0.12, 1.2, std('#c8c8c8', { metalness: 0.6, roughness: 0.3 }), -1, 1.46, -3.2));
  for (const x of [-3, 1]) { const t = new THREE.Mesh(new THREE.CylinderGeometry(0.7, 0.7, 0.08, 20), std('#e8342e')); t.position.set(x, 1.2, 2.2); grp.add(t); grp.add(box(0.1, 1.2, 0.1, std('#ccc'), x, 0.6, 2.2)); }
  const l = new THREE.PointLight('#fff0c8', 40, 18); l.position.set(0, 6.5, 0); grp.add(l);
}
function balcony(grp, o) {
  const fl = new THREE.Mesh(new THREE.PlaneGeometry(14, 10), std('#8a7a6a')); fl.rotation.x = -Math.PI / 2; fl.position.z = -1; fl.receiveShadow = true; grp.add(fl);
  grp.add(box(14, 1.2, 0.15, std('#b8d8e8', { transparent: true, opacity: 0.35, roughness: 0.05 }), 0, 0.6, -3.6), box(14, 0.12, 0.2, std('#ccc', { metalness: 0.7 }), 0, 1.25, -3.6));
  for (let i = 0; i < 40; i++) { const h = 8 + (i * 53 % 30), w = 3 + (i % 4); const b = new THREE.Mesh(new THREE.BoxGeometry(w, h, 3), new THREE.MeshStandardMaterial({ map: facadeTex('#1e2234', Math.round(h / 2), 3, true) })); b.position.set(-60 + i * 3.1, h / 2 - 14, -40 - (i % 5) * 6); grp.add(b); }
  const moon = new THREE.Mesh(new THREE.CircleGeometry(2.4, 32), new THREE.MeshBasicMaterial({ color: '#fff4d0', fog: false })); moon.position.set(10, 22, -70); grp.add(moon);
  grp.add(box(2.2, 0.15, 1.6, std('#5a3a20'), -3.4, 1.2, -1.8)); bush(grp, 4.6, 0.9, -2.8, 0.6, 0.8, 300); grp.add(box(0.7, 0.6, 0.7, std('#c86a3a'), 4.6, 0.3, -2.8));
  stringLights(grp, -6, 6, 4.2, -3.4, 24, ['#fff0b0']);
  const l = new THREE.PointLight('#ffd8a0', 18, 12); l.position.set(0, 3.8, -2.4); grp.add(l);
}

function beachSunset(grp, o) {
  const sc = cvs(256, 256), g = sc.getContext('2d'); g.fillStyle = '#f0d0a0'; g.fillRect(0, 0, 256, 256); for (let i = 0; i < 4000; i++) { g.fillStyle = rnd() < .5 ? 'rgba(160,110,60,.2)' : 'rgba(255,240,210,.3)'; g.fillRect(rnd() * 256, rnd() * 256, 2, 2); }
  const sand = new THREE.Mesh(new THREE.PlaneGeometry(200, 200), new THREE.MeshStandardMaterial({ map: tex(sc, [40, 40]) })); sand.rotation.x = -Math.PI / 2; sand.receiveShadow = true; grp.add(sand);
  const sea = new THREE.Mesh(new THREE.PlaneGeometry(400, 200), new THREE.MeshStandardMaterial({ color: '#c86a8a', roughness: 0.1, metalness: 0.5 })); sea.rotation.x = -Math.PI / 2; sea.position.set(0, 0.03, -108); grp.add(sea);
  const sun = new THREE.Mesh(new THREE.CircleGeometry(6, 32), new THREE.MeshBasicMaterial({ color: '#ffd080', fog: false })); sun.position.set(0, 5, -150); grp.add(sun);
  const k = new THREE.Group(); k.add(box(4, 0.2, 3, std('#c8a070'), 0, 3, 0)); for (const [x, z] of [[-1.8, -1.3], [1.8, -1.3], [-1.8, 1.3], [1.8, 1.3]]) k.add(box(0.2, 3, 0.2, std('#8a6a3a'), x, 1.5, z)); const rf = new THREE.Mesh(new THREE.ConeGeometry(3.4, 1.6, 4), std('#d8b060', { flatShading: true })); rf.rotation.y = Math.PI / 4; rf.position.y = 3.9; k.add(rf); k.add(box(3.6, 1.2, 0.3, std('#2a8ad8'), 0, 0.6, 1.3)); k.position.set(5.5, 0, -5); grp.add(k);
  const sg = new THREE.Mesh(new THREE.PlaneGeometry(2.4, 0.6), new THREE.MeshBasicMaterial({ map: signTex('QUIOSQUE', '#2a8ad8', '#ffffff') })); sg.position.set(5.5, 2.4, -3.6); grp.add(sg);
  for (const [x, c] of [[-4, '#f0c040'], [-1.5, '#e8342e']]) { const um = new THREE.Mesh(new THREE.ConeGeometry(1.6, 0.7, 12), std(c)); um.position.set(x, 2.6, -4); um.castShadow = true; grp.add(um); grp.add(box(0.07, 2.6, 0.07, std('#eee'), x, 1.3, -4)); }
}
function restaurant(grp, o) {
  const wall = new THREE.MeshStandardMaterial({ map: wallTex('#3a2a30') }); const back = new THREE.Mesh(new THREE.PlaneGeometry(20, 9), wall); back.position.set(0, 4.5, -4.5); grp.add(back); for (const s of [-1, 1]) { const w = new THREE.Mesh(new THREE.PlaneGeometry(18, 9), wall); w.position.set(s * 8, 4.5, 3); w.rotation.y = -s * Math.PI / 2; grp.add(w); }
  const fl = new THREE.Mesh(new THREE.PlaneGeometry(20, 20), std('#1a1414', { roughness: 0.3, metalness: 0.2 })); fl.rotation.x = -Math.PI / 2; fl.receiveShadow = true; grp.add(fl); const ce = new THREE.Mesh(new THREE.PlaneGeometry(20, 20), std('#141010')); ce.rotation.x = Math.PI / 2; ce.position.y = 7.5; grp.add(ce);
  for (let i = -3; i <= 3; i++) { grp.add(box(0.04, 2.2, 0.04, std('#222'), i * 2.2, 6.4, -2)); const b = new THREE.Mesh(new THREE.SphereGeometry(0.26, 12, 8), glow('#ffc070')); b.position.set(i * 2.2, 5.2, -2); grp.add(b); }
  grp.add(box(20, 3.2, 0.1, std('#6a4a2a'), 0, 1.6, -4.42)); for (let i = -4; i <= 4; i++) grp.add(box(0.06, 3.2, 0.12, std('#4a3018'), i * 2, 1.6, -4.38));
  for (let k = 0; k < 3; k++) { const art = new THREE.Mesh(new THREE.PlaneGeometry(1.6, 1.1), glow(['#c8a050', '#a85a3a', '#5a7a9a'][k])); art.position.set(-4 + k * 4, 4.8, -4.4); grp.add(art); grp.add(box(1.8, 1.3, 0.05, std('#c8a050', { metalness: 0.8, roughness: 0.3 }), -4 + k * 4, 4.8, -4.45)); }
  for (const x of [-4.5, 4.5]) { const t = new THREE.Mesh(new THREE.CylinderGeometry(0.9, 0.9, 0.08, 24), std('#ffffff')); t.position.set(x, 1.5, -2.6); grp.add(t); grp.add(box(0.12, 1.5, 0.12, std('#222'), x, 0.75, -2.6)); const cd = new THREE.Mesh(new THREE.CylinderGeometry(0.07, 0.07, 0.3, 8), glow('#ffe0a0')); cd.position.set(x, 1.7, -2.6); grp.add(cd); }
  const l = new THREE.PointLight('#ffb060', 34, 16); l.position.set(0, 5, 0); grp.add(l);
}
function feira(grp, o) {
  const gr = new THREE.Mesh(new THREE.PlaneGeometry(200, 200), new THREE.MeshStandardMaterial({ map: tex(concreteTex('#8a8a90'), [50, 50]) })); gr.rotation.x = -Math.PI / 2; gr.receiveShadow = true; grp.add(gr);
  const cols = ['#e8342e', '#2a8ad8', '#f0c040', '#2ab86a', '#e86a9a', '#f07a2a'], names = ['PASTEL', 'CALDO DE CANA', 'FRUTAS', 'VERDURAS', 'FLORES', 'TAPIOCA'];
  for (let i = 0; i < 6; i++) { const x = -10 + i * 4.2, st = new THREE.Group(); st.add(box(3.6, 1.1, 1.4, std('#c8a070'), 0, 0.55, 0)); for (const dx of [-1.7, 1.7]) for (const dz of [-0.6, 0.6]) st.add(box(0.08, 2.8, 0.08, std('#888'), dx, 1.4, dz)); const aw = box(4.0, 0.12, 2.0, std(cols[i]), 0, 2.85, 0.1); aw.rotation.x = -0.12; st.add(aw);
    for (let k = 0; k < 8; k++) { const f = new THREE.Mesh(new THREE.SphereGeometry(0.16, 8, 6), std(['#e8342e', '#f0c040', '#2ab86a', '#f07a2a'][(k + i) % 4])); f.position.set(-1.4 + k * 0.4, 1.25, -0.2 + (k % 2) * 0.3); st.add(f); }
    st.position.set(x, 0, -5); grp.add(st); const sg = new THREE.Mesh(new THREE.PlaneGeometry(3.4, 0.55), new THREE.MeshBasicMaterial({ map: signTex(names[i], cols[i], '#ffffff') })); sg.position.set(x, 2.45, -4.25); grp.add(sg); }
  for (let i = 0; i < 6; i++) { const b = new THREE.Mesh(new THREE.BoxGeometry(5, 8 + (i % 3) * 2, 4), new THREE.MeshStandardMaterial({ map: facadeTex(['#e8d8c0', '#c8d8e0', '#e8c8b8'][i % 3], 3, 3, false) })); b.position.set(-12 + i * 5, 4 + (i % 3), -12); grp.add(b); }
}
function lariRoom(grp, o) {
  roomShell(grp, '#f6f2ee', std('#e8e0d6'), 18, 18, 7.5, '#ffffff');
  const rl = new THREE.Mesh(new THREE.TorusGeometry(0.7, 0.07, 10, 40), glow('#ffffff')); rl.position.set(3.0, 3.0, -2.6); grp.add(rl); grp.add(box(0.05, 2.6, 0.05, std('#222'), 3.0, 1.3, -2.6));
  grp.add(box(3.2, 0.12, 1.2, std('#ffffff'), -3.0, 1.6, -3.8)); grp.add(box(1.2, 1.6, 0.08, std('#e8c8b8'), -3.0, 2.6, -4.3)); grp.add(box(0.06, 1.6, 0.06, std('#c8a070'), -4.4, 0.8, -3.8), box(0.06, 1.6, 0.06, std('#c8a070'), -1.6, 0.8, -3.8));
  for (let i = 0; i < 9; i++) { const p = new THREE.Mesh(new THREE.PlaneGeometry(0.55, 0.55), glow(['#f0d8c8', '#c8e0f0', '#f0e0a0'][i % 3])); p.position.set(-0.6 + (i % 3) * 0.7, 4.0 + Math.floor(i / 3) * 0.7, -4.4); grp.add(p); }
  bush(grp, 5.2, 1.4, -3.6, 0.6, 0.9, 300); grp.add(box(0.7, 0.7, 0.7, std('#ffffff'), 5.2, 0.35, -3.6));
  const l = new THREE.PointLight('#fff8f0', 34, 18); l.position.set(0, 6.2, 0.6); grp.add(l);
}
function tribunal(grp, o) {
  roomShell(grp, '#c8a070', new THREE.MeshStandardMaterial({ map: woodTex(), roughness: 0.7 }), 18, 18, 8, '#e8d8b8');
  const wd = std('#6a3e1e'), dk = std('#4a2a14');
  for (let k = 0; k < 9; k++) grp.add(box(0.12, 3.2, 0.1, dk, -8 + k * 2, 1.6, -4.4));
  grp.add(box(16, 0.18, 0.15, dk, 0, 3.2, -4.4));
  grp.add(box(5.2, 2.4, 1.4, wd, 0, 1.2, -3.2), box(5.6, 0.2, 1.7, dk, 0, 2.5, -3.2), box(3.2, 1.4, 0.3, std('#7a1a1a'), 0, 4.0, -4.3));
  const sg = new THREE.Mesh(new THREE.PlaneGeometry(3.0, 0.75), new THREE.MeshBasicMaterial({ map: signTex('TRIBUNAL', '#7a1a1a', '#ffd23a') })); sg.position.set(0, 5.4, -4.42); grp.add(sg);
  for (const x of [-4.6, 4.6]) { grp.add(box(2.4, 1.2, 1.0, wd, x, 0.6, -1.8)); grp.add(box(2.6, 0.12, 1.2, dk, x, 1.25, -1.8)); }
  for (let r = 0; r < 2; r++) grp.add(box(12, 0.9, 0.6, wd, 0, 0.45, 2.6 + r * 1.6));
  grp.add(box(0.1, 4.5, 0.1, std('#ccc'), 5.6, 2.25, -3.9)); const fl = new THREE.Mesh(new THREE.PlaneGeometry(1.0, 0.7), std('#2a9a4a', { side: THREE.DoubleSide })); fl.position.set(6.1, 4.1, -3.9); grp.add(fl);
  const l = new THREE.PointLight('#ffe8c0', 40, 20); l.position.set(0, 7, 1); grp.add(l);
}
function porao(grp, o) {
  const c = cvs(256, 256), g = c.getContext('2d'); g.fillStyle = '#5a5048'; g.fillRect(0, 0, 256, 256); for (let y = 0; y < 8; y++) for (let x = 0; x < 4; x++) { g.fillStyle = `hsl(25,${8 + rnd() * 8}%,${28 + rnd() * 10}%)`; g.fillRect(x * 64 + (y % 2) * 32 + 3, y * 32 + 3, 58, 26); }
  const wall = new THREE.MeshStandardMaterial({ map: tex(c, [5, 3]), roughness: 1 }); const back = new THREE.Mesh(new THREE.PlaneGeometry(18, 9), wall); back.position.set(0, 4.5, -4.5); grp.add(back);
  for (const s of [-1, 1]) { const w = new THREE.Mesh(new THREE.PlaneGeometry(16, 9), wall); w.position.set(s * 7, 4.5, 3); w.rotation.y = -s * Math.PI / 2; grp.add(w); }
  const fl = new THREE.Mesh(new THREE.PlaneGeometry(18, 18), std('#4a4038')); fl.rotation.x = -Math.PI / 2; fl.receiveShadow = true; grp.add(fl);
  grp.add(box(1.6, 3.2, 1.4, std('#7a3a1a', { metalness: 0.5 }), 4.2, 1.6, -3.4), box(0.4, 3.5, 0.4, std('#555', { metalness: 0.6 }), 4.2, 4.8, -3.4));
  for (let k = 0; k < 6; k++) grp.add(box(2.4, 0.25, 1.0, std('#6a4a2a'), -4.6, 0.3 + k * 0.62, 1.0 - k * 0.9));
  const bulb = new THREE.Mesh(new THREE.SphereGeometry(0.18, 16, 12), new THREE.MeshBasicMaterial({ color: '#ffe08a' })); bulb.position.set(0, 6.2, 0); grp.add(bulb);
  const l = new THREE.PointLight('#ffc870', 26, 14); l.position.set(0, 6, 0.5); grp.add(l);
}
function hospital(grp, o) {
  roomShell(grp, '#dff0ea', std('#cfd8d4'), 18, 18, 7.5, '#ffffff');
  grp.add(box(16, 1.4, 0.1, std('#7ac8b0'), 0, 0.7, -4.4));
  grp.add(box(3.6, 0.6, 1.8, std('#f4f4f4'), -2.6, 1.0, -3.0), box(3.8, 0.12, 2.0, std('#bbb', { metalness: 0.6 }), -2.6, 0.65, -3.0), box(0.9, 0.5, 1.6, std('#ffffff'), -4.0, 1.5, -3.0));
  grp.add(box(0.08, 3.6, 0.08, std('#ccc', { metalness: 0.7 }), 0.2, 1.8, -3.6), box(0.5, 0.7, 0.2, std('#cfe8ff', { transparent: true, opacity: 0.8 }), 0.2, 3.4, -3.6));
  grp.add(box(1.2, 0.9, 0.5, std('#333'), 2.4, 3.6, -4.2)); const sc = new THREE.Mesh(new THREE.PlaneGeometry(1.0, 0.7), new THREE.MeshBasicMaterial({ color: '#2a4a3a' })); sc.position.set(2.4, 3.6, -3.94); grp.add(sc);
  const sg = new THREE.Mesh(new THREE.PlaneGeometry(3.2, 0.8), new THREE.MeshBasicMaterial({ map: signTex('HOSPITAL', '#ffffff', '#e8342e') })); sg.position.set(3.4, 5.6, -4.42); grp.add(sg);
  const l = new THREE.PointLight('#ffffff', 36, 18); l.position.set(0, 6.8, 0.5); grp.add(l);
}
export function buildEnv(name) {
  seed = 11; const grp = new THREE.Group(); const o = { group: grp, fog: null, bg: null };
  const night = name.endsWith('noite') || name.endsWith('chuva'), inside = ['sala_chefe', 'restaurante', 'lari_quarto', 'loft', 'boteco', 'varanda', 'gamer', 'lojagames', 'shopping', 'rodoviaria', 'role', 'jantar', 'coworking', 'banheiro', 'julia_quarto', 'tribunal', 'porao', 'hospital'].includes(name) || name.startsWith('apto') || name === 'callcenter' || name.startsWith('cozinha') || name === 'casa_fria' || name.startsWith('quarto') || name === 'escritorio' || name === 'onibus', manha = name === 'manha';
  const sun = new THREE.DirectionalLight(night ? '#8aa0ff' : '#fff0cc', night ? 0.7 : 2.8); sun.position.set(-10, 16, 9); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); Object.assign(sun.shadow.camera, { left: -26, right: 26, top: 26, bottom: -26, near: 1, far: 80 }); sun.shadow.bias = -0.0005; sun.shadow.normalBias = 0.03; grp.add(sun, sun.target); o.sun = sun;
  if (inside) {
    const cold = name === 'casa_fria'; sun.intensity = cold ? 1.0 : (night ? 0.9 : 2.2); sun.color.set(cold ? '#b8c8ff' : night ? '#8a9aff' : '#ffe6b0'); o.sunFix = [-6, 9, 8];
    grp.add(new THREE.HemisphereLight(cold ? '#b0c0dc' : '#ffe8c8', cold ? '#404858' : '#7a5030', cold ? 0.7 : night ? 0.55 : 0.95)); o.bg = new THREE.Color('#201810');
    if (name.startsWith('quarto')) { const day = name === 'quarto_dia'; sun.intensity = day ? 2.4 : 1.3; sun.color.set(day ? '#fff0d0' : '#ffb888'); o.sunFix = [5, 9, 6]; bedroom(grp, name); }
    else if (name.startsWith('apto')) { const nt = name !== 'apto'; sun.intensity = nt ? 0.8 : 2.0; sun.color.set(nt ? '#8a9aff' : '#fff0d8'); o.sunFix = [-5, 9, 7]; apartment(grp, o, nt); }
    else if (name === 'sala_chefe') { sun.intensity = 1.8; o.sunFix = [-4, 9, 8]; roomShell(grp, '#dfe8f0', std('#6a5a4a'), 18, 18, 7.5, '#f8f8f8'); const wn = new THREE.Mesh(new THREE.PlaneGeometry(5, 3.2), new THREE.MeshBasicMaterial({ map: facadeTex('#8ab0d0', 4, 6, false) })); wn.position.set(2.4, 4.2, -4.45); grp.add(wn); grp.add(box(5.3, 0.15, 0.15, std('#333'), 2.4, 5.85, -4.4), box(5.3, 0.15, 0.15, std('#333'), 2.4, 2.55, -4.4)); grp.add(box(2.2, 4.0, 0.7, std('#5a3a20'), -4.2, 2.0, -4.0)); for (let r = 0; r < 4; r++) for (let k = 0; k < 6; k++) grp.add(box(0.22, 0.6, 0.4, std(['#e8342e', '#2a6ac8', '#f0c040', '#2ab86a', '#8a4ad8'][(r + k) % 5]), -5.0 + k * 0.3, 0.6 + r * 0.95, -3.8)); const pl = new THREE.Mesh(new THREE.PlaneGeometry(1.6, 0.4), new THREE.MeshBasicMaterial({ map: signTex('DIRETOR', '#141010', '#ffd23a') })); pl.position.set(-1.0, 5.5, -4.44); grp.add(pl); bush(grp, 5.6, 1.2, -3.6, 0.6, 0.8, 300); const l = new THREE.PointLight('#ffffff', 30, 18); l.position.set(0, 6.2, 0.5); grp.add(l); }
    else if (name === 'restaurante') { sun.intensity = 0.8; sun.color.set('#ffb070'); o.sunFix = [-4, 9, 7]; restaurant(grp, o); }
    else if (name === 'lari_quarto') { sun.intensity = 2.0; o.sunFix = [-4, 9, 7]; lariRoom(grp, o); }
    else if (name === 'loft') { sun.intensity = 0.4; sun.color.set('#8a8aff'); o.sunFix = [-4, 9, 7]; loft(grp, o); }
    else if (name === 'boteco') { sun.intensity = 1.6; o.sunFix = [-4, 9, 8]; boteco(grp, o); }
    else if (name === 'varanda') { sun.intensity = 0.5; sun.color.set('#8a9aff'); o.sunFix = [3, 9, 6]; o.bg = skyTex(true); o.fog = new THREE.Fog('#1a2448', 30, 120); balcony(grp, o); }
    else if (name === 'role') { sun.intensity = 0.5; sun.color.set('#8a7aff'); o.sunFix = [-4, 9, 7]; o.bg = skyTex(true); rooftop(grp, o); }
    else if (name === 'jantar') { sun.intensity = 1.6; o.sunFix = [-4, 9, 8]; diningRoom(grp, o); }
    else if (name === 'coworking') { sun.intensity = 1.8; o.sunFix = [-4, 10, 9]; coworking(grp, o); }
    else if (name === 'banheiro') { sun.intensity = 1.4; o.sunFix = [-3, 9, 7]; bathroom(grp, o); }
    else if (name === 'julia_quarto') { sun.intensity = 2.0; o.sunFix = [-4, 9, 7]; girlRoom(grp, o); }
    else if (name === 'gamer') { sun.intensity = 0.5; sun.color.set('#8a7aff'); o.sunFix = [-4, 9, 7]; gamerRoom(grp, o); }
    else if (name === 'lojagames') { sun.intensity = 1.2; o.sunFix = [-4, 9, 8]; gameStore(grp, o); }
    else if (name === 'shopping') { sun.intensity = 1.8; o.sunFix = [-4, 10, 9]; mall(grp, o); }
    else if (name === 'rodoviaria') { sun.intensity = 2.0; o.sunFix = [-4, 10, 9]; busStation(grp, o); }
    else if (name === 'callcenter') { sun.intensity = 1.6; o.sunFix = [-4, 10, 10]; callcenter(grp, o); }
    else if (name === 'onibus') { sun.intensity = 1.6; o.sunFix = [-6, 9, 4]; bus(grp, o); }
    else if (name === 'tribunal') { sun.intensity = 1.6; o.sunFix = [-4, 10, 9]; tribunal(grp, o); }
    else if (name === 'porao') { sun.intensity = 0.5; sun.color.set('#ffc890'); o.sunFix = [-4, 9, 7]; porao(grp, o); }
    else if (name === 'hospital') { sun.intensity = 1.8; sun.color.set('#ffffff'); o.sunFix = [-4, 10, 9]; hospital(grp, o); }
    else if (name === 'escritorio') { sun.intensity = 1.8; sun.color.set('#ffffff'); o.sunFix = [-4, 10, 10]; office(grp); }
    else room(grp, o, name);
    o.fx = () => { }; return o;
  }
  grp.add(new THREE.HemisphereLight(night ? '#5a6aa8' : '#d6e8ff', night ? '#2a2030' : '#9a5a3a', night ? 0.55 : 1.1));
  o.bg = skyTex(night); o.fog = new THREE.Fog(night ? '#1a2448' : '#efe0c4', 25, 95);
  if (manha) { const c = cvs(64, 512), g = c.getContext('2d'), gr = g.createLinearGradient(0, 0, 0, 512); gr.addColorStop(0, '#4a6ab8'); gr.addColorStop(0.45, '#f0a0a0'); gr.addColorStop(0.75, '#ffc880'); gr.addColorStop(1, '#ffe8b8'); g.fillStyle = gr; g.fillRect(0, 0, 64, 512); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; o.bg = t; o.fog = new THREE.Fog('#ffd8b0', 20, 90); sun.color.set('#ffc890'); sun.intensity = 2.2; o.sunLow = true;
    const sd = new THREE.Mesh(new THREE.CircleGeometry(4, 32), new THREE.MeshBasicMaterial({ color: '#fff0c0', fog: false })); sd.position.set(0, 7, -90); grp.add(sd); }
  if (name.startsWith('cidade')) { cityStreet(grp, o, night, name.endsWith('chuva')); o.fx = () => { }; return o; }
  if (name.startsWith('periferia')) { periferia(grp, o, night); o.fx = () => { }; return o; }
  if (name === 'praia_tarde') { const c = cvs(64, 512), g = c.getContext('2d'), gr = g.createLinearGradient(0, 0, 0, 512); gr.addColorStop(0, '#3a4a9a'); gr.addColorStop(0.5, '#e87a8a'); gr.addColorStop(1, '#ffc880'); g.fillStyle = gr; g.fillRect(0, 0, 64, 512); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; o.bg = t; o.fog = new THREE.Fog('#f0a890', 40, 170); sun.color.set('#ffb880'); sun.intensity = 2.0; o.sunLow = true; beachSunset(grp, o); o.fx = () => { }; return o; }
  if (name === 'feira') { feira(grp, o); o.fx = () => { }; return o; }
  if (name === 'praia') { o.fog = new THREE.Fog('#d8ecf8', 40, 160); beach(grp, o); o.fx = t => { if (o.foam) o.foam.position.z = -10.2 + Math.sin(t * 1.2) * 0.4; }; return o; }
  const ground = new THREE.Mesh(new THREE.PlaneGeometry(240, 240), new THREE.MeshStandardMaterial({ map: tex(dirtTex(), [40, 40]), roughness: 1 })); ground.rotation.x = -Math.PI / 2; ground.receiveShadow = true; grp.add(ground);
  {
    const cols = ['#f3e4c4', '#bfe0e8', '#f2c6c0', '#f4dc8a', '#d8ecc0', '#f0d0a8'];
    for (let i = 0; i < 7; i++) { house(grp, -8.6, 6 - i * 8.5, 7, 4.2, 6, cols[i % 6], Math.PI / 2, night); house(grp, 8.6, 2 - i * 8.5, 7, 4.4, 6, cols[(i + 3) % 6], -Math.PI / 2, night); }
    for (let i = 0; i < 6; i++) { tree(grp, -5.2, 2 - i * 9.5, 1.05 + rnd() * 0.25); tree(grp, 5.4, -2 - i * 9.5, 1.0 + rnd() * 0.25); }
    bush(grp, -4.5, 0.8, 3.5, 1.4, 1.0, 900); bush(grp, 5, 0.7, 2.5, 1.2, 0.9, 800);
    if (name !== 'escola') bush(grp, -3.5, 0.9, -5, 1.4, 1.0, 800);
    const pm = std('#6a5440'); for (let i = 0; i < 5; i++) { grp.add(box(0.28, 9, 0.28, pm, 6.6, 4.5, 4 - i * 16)); grp.add(box(2.6, 0.18, 0.18, pm, 6.6, 8.4, 4 - i * 16)); }
    const fence = std('#c8a070'); for (let i = 0; i < 40; i++) grp.add(box(0.12, 1.1, 0.12, fence, -6.4, 0.55, 6 - i * 1.2)); grp.add(box(0.06, 0.12, 48, fence, -6.4, 0.85, -18));
    if (name === 'escola') {
      const sb = new THREE.Mesh(new THREE.BoxGeometry(12, 6, 5), new THREE.MeshStandardMaterial({ map: wallTex('#f2d27a'), roughness: 0.9 })); sb.position.set(0, 3, -9); sb.castShadow = sb.receiveShadow = true; grp.add(sb);
      grp.add(box(12.6, 0.5, 5.6, std('#b4532e'), 0, 6.25, -9)); const st = new THREE.Mesh(new THREE.PlaneGeometry(5, 1.25), new THREE.MeshBasicMaterial({ map: signTex('ESCOLA', '#2a6ac8', '#ffffff') })); st.position.set(0, 4.9, -6.47); grp.add(st);
      grp.add(box(2.2, 3.0, 0.15, std('#6a4020'), 0, 1.5, -6.45)); for (const x of [-4, 4]) { grp.add(box(1.6, 1.4, 0.12, std('#ffffff'), x, 3, -6.45)); grp.add(box(1.3, 1.1, 0.14, std('#9fd0f0', { roughness: 0.2 }), x, 3, -6.44)); }
      const gate = std('#3a3a44'); for (let i = 0; i < 18; i++) grp.add(box(0.08, 1.6, 0.08, gate, -6 + i * 0.7, 0.8, -3.5)); grp.add(box(12, 0.1, 0.1, gate, 0, 1.5, -3.5));
      grp.add(box(0.12, 7, 0.12, std('#ccc'), 5.2, 3.5, -5)); const fl = new THREE.Mesh(new THREE.PlaneGeometry(1.4, 0.9), std('#2a9a4a', { side: THREE.DoubleSide })); fl.position.set(5.9, 6.4, -5); grp.add(fl); o.flag = fl;
    }
    if (night) { const moon = new THREE.Mesh(new THREE.CircleGeometry(2.2, 32), new THREE.MeshBasicMaterial({ color: '#fff4d0', fog: false })); moon.position.set(-14, 26, -70); grp.add(moon); }
  }
  const dust = []; for (let i = 0; i < 400; i++) dust.push((rnd() - 0.5) * 30, rnd() * 7, 10 - rnd() * 40); const pg = new THREE.BufferGeometry(); pg.setAttribute('position', new THREE.Float32BufferAttribute(dust, 3)); o.dust = new THREE.Points(pg, new THREE.PointsMaterial({ color: night ? '#c8d4ff' : '#fff2d0', size: 0.06, transparent: true, opacity: 0.7 })); grp.add(o.dust);
  o.fx = t => { o.dust.position.x = Math.sin(t * 0.3) * 0.6; o.dust.position.y = Math.sin(t * 0.5) * 0.15; if (o.flag) o.flag.rotation.y = Math.sin(t * 3) * 0.3; };
  return o;
}
