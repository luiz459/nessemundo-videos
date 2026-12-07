import asyncio, sys, json, subprocess, threading, socketserver, http.server, os
from playwright.async_api import async_playwright
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
class S(socketserver.ThreadingTCPServer): allow_reuse_address = True
def serve(port): s = S(('127.0.0.1', port), H); threading.Thread(target=s.serve_forever, daemon=True).start(); return s
async def render(shots, out, fps=30, port=8767, size=(1080, 1920)):
    serve(port)
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
        pg = await b.new_page(viewport={'width': size[0], 'height': size[1]}); msgs = []
        pg.on('console', lambda m: msgs.append(m.text) if 'error' in m.text.lower() else None); pg.on('pageerror', lambda e: msgs.append('PAGEERR ' + str(e)))
        await pg.goto(f'http://127.0.0.1:{port}/index2.html'); await pg.wait_for_function('window.ready===true', timeout=60000)
        ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'image2pipe', '-framerate', str(fps), '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-r', str(fps), out], stdin=subprocess.PIPE)
        for sp in shots:
            await pg.evaluate('s=>window.setupShot(s)', sp)
            n = round(sp['dur'] * fps)
            for k in range(n):
                await pg.evaluate('([t,s])=>window.frame(t,s)', [k / fps, sp])
                ff.stdin.write(await pg.screenshot(type='jpeg', quality=93))
            print('shot done', sp.get('name'), msgs[:3], flush=True)
        ff.stdin.close(); ff.wait(); await b.close()
if __name__ == '__main__':
    spec = json.load(open(sys.argv[1])); asyncio.run(render(spec['shots'], sys.argv[2], port=int(sys.argv[3]) if len(sys.argv) > 3 else 8767))
