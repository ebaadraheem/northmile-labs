"""Build + render demos. usage: python3 run.py slug [slug...] [--shots-only] [--video-only] [--check t1,t2]"""
import sys, os, asyncio, importlib.util, subprocess, shutil
from playwright.async_api import async_playwright
ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ROOT, "kit"))

def load(slug):
    spec = importlib.util.spec_from_file_location(slug, os.path.join(ROOT, "specs", slug + ".py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m

async def render_one(browser, slug, shots_only, video_only, check):
    m = load(slug)
    d = os.path.join(ROOT, "demos", slug); os.makedirs(d, exist_ok=True)
    out = os.path.join(ROOT, "final", slug); os.makedirs(out, exist_ok=True)
    async def open_page(name, html, w, h, scale):
        p = os.path.join(d, name + ".html"); open(p, "w").write(html)
        ctx = await browser.new_context(viewport={"width": w, "height": h}, device_scale_factor=scale)
        pg = await ctx.new_page(); await pg.goto("file://" + p); await pg.wait_for_timeout(500)
        return ctx, pg
    if not video_only:
        for name, html, w, h, still in m.SHOTS:
            ctx, pg = await open_page(name, html, w, h, 1.5)
            await pg.evaluate(f"render({still})"); await pg.wait_for_timeout(100)
            png = os.path.join(out, name + ".png"); await pg.screenshot(path=png); await ctx.close()
            subprocess.run(["python3", "-c", f"from PIL import Image; Image.open('{png}').convert('RGB').save('{png[:-4]}.webp', quality=86)"], check=True)
    if not shots_only and hasattr(m, "VIDEO"):
        html, w, h, dur, poster = m.VIDEO
        if check:
            ctx, pg = await open_page("video", html, w, h, 1)
            for t in check:
                await pg.evaluate(f"render({t})"); await pg.screenshot(path=os.path.join(out, f"check-{t}.jpg"), type="jpeg", quality=85)
            await ctx.close(); return
        ctx, pg = await open_page("video", html, w, h, 1.5)
        fdir = os.path.join(d, "frames"); shutil.rmtree(fdir, ignore_errors=True); os.makedirs(fdir)
        n = int(dur * 30)
        for i in range(n):
            await pg.evaluate(f"render({i/30:.4f})")
            await pg.screenshot(path=os.path.join(fdir, f"f{i:05d}.jpg"), type="jpeg", quality=92)
        await ctx.close()
        mp4 = os.path.join(out, "video.mp4")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", "30", "-i", os.path.join(fdir, "f%05d.jpg"),
                        "-c:v", "libx264", "-preset", "veryfast", "-crf", "23", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
                        "-vf", "scale=trunc(iw/2)*2:trunc(ih/2)*2", mp4], check=True)
        pi = min(n - 1, int(poster * 30))
        subprocess.run(["python3", "-c", f"from PIL import Image; Image.open('{fdir}/f{pi:05d}.jpg').save('{out}/video-poster.webp', quality=84)"], check=True)
        shutil.rmtree(fdir)

async def main():
    args = [x for x in sys.argv[1:] if not x.startswith("--")]
    flags = [x for x in sys.argv[1:] if x.startswith("--")]
    check = None
    if "--check" in sys.argv:
        check = [float(x) for x in sys.argv[sys.argv.index("--check") + 1].split(",")]
        args = [x for x in args if x != sys.argv[sys.argv.index("--check") + 1]]
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox", "--no-proxy-server"])
        for slug in args:
            await render_one(b, slug, "--shots-only" in flags, "--video-only" in flags, check)
            print("done", slug, flush=True)
        await b.close()
asyncio.run(main())
