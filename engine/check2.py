import asyncio, json, sys, threading, socketserver, http.server, os
from playwright.async_api import async_playwright
os.chdir(os.path.dirname(os.path.abspath(__file__)))
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
socketserver.ThreadingTCPServer.allow_reuse_address = True
srv = socketserver.ThreadingTCPServer(('127.0.0.1', 8768), H); threading.Thread(target=srv.serve_forever, daemon=True).start()
async def m():
    shots = json.load(open(sys.argv[1]))['shots']
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
        pg = await b.new_page(viewport={'width': 1080, 'height': 1920}); pg.on('pageerror', lambda e: print('ERR', e))
        await pg.goto('http://127.0.0.1:8768/index2.html'); await pg.wait_for_function('window.ready===true')
        for i, s in enumerate(shots):
            await pg.evaluate('s=>window.setupShot(s)', s); await pg.evaluate('([t,s])=>window.frame(t,s)', [s['dur'] * 0.7, s])
            await pg.screenshot(path=f'v3/chk_{i:02d}.jpg', type='jpeg', quality=80)
        await b.close()
asyncio.run(m())
