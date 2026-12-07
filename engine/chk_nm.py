# Um quadro por plano (no ponto t=frac*dur) + folha de contato. Uso: python3 chk_nm.py 40 [frac]
import asyncio, json, sys, threading, socketserver, http.server, os, subprocess
from playwright.async_api import async_playwright
os.chdir(os.path.dirname(os.path.abspath(__file__)))
ep = sys.argv[1]; frac = float(sys.argv[2]) if len(sys.argv) > 2 else 0.75; D = f'/home/claude/ep{ep}/chk'; os.makedirs(D, exist_ok=True)
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
socketserver.ThreadingTCPServer.allow_reuse_address = True
port = 8790 + int(ep) % 10; srv = socketserver.ThreadingTCPServer(('127.0.0.1', port), H); threading.Thread(target=srv.serve_forever, daemon=True).start()
async def m():
    shots = json.load(open(f'/home/claude/ep{ep}/shots.json'))['shots']
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
        pg = await b.new_page(viewport={'width': 1080, 'height': 1920}); pg.on('pageerror', lambda e: print('ERR', e))
        await pg.goto(f'http://127.0.0.1:{port}/index2.html'); await pg.wait_for_function('window.ready===true')
        for i, s in enumerate(shots):
            await pg.evaluate('s=>window.setupShot(s)', s); t = s['dur'] * frac
            for k in range(3): await pg.evaluate('([t,s])=>window.frame(t,s)', [t, s])
            await pg.screenshot(path=f'{D}/{i:02d}.jpg', type='jpeg', quality=70)
        await b.close()
asyncio.run(m())
subprocess.run(f"ffmpeg -v error -y -pattern_type glob -i '{D}/*.jpg' -vf scale=270:480,tile=8x3 -frames:v 1 {D}/../sheet.jpg", shell=True)
print('ok')
