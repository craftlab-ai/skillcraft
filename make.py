#!/usr/bin/env python3
"""skillcraft: script + scenes -> vertical 9:16 MP4 with narration, word-by-word captions and short sound effects (no music).

Usage: python3 make.py examples/rewindcraft [--theme lime|neon] [--mascot] [--out out]
"""
import argparse, json, shutil, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).parent.resolve()
sys.path.insert(0, str(ROOT / "skillcraft"))

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("project"); ap.add_argument("--theme", default="lime"); ap.add_argument("--out", default="out")
    ap.add_argument("--workers", type=int, default=4); ap.add_argument("--fps", type=int, default=30)
    ap.add_argument("--audio-dir", default=None, help="folder with ready-made voice files, one per sentence (01, 02, ...)")
    ap.add_argument("--mascot", action="store_true", help="show the mascot (off by default)")
    ap.add_argument("--chrome", default="-", help="path to Chrome/Chromium (optional)")
    a = ap.parse_args()
    proj = Path(a.project).resolve(); out = (Path(a.out) / proj.name).resolve(); out.mkdir(parents=True, exist_ok=True)
    script = json.loads((proj / "script.json").read_text())
    import tts
    tim = tts.from_audio(script, out, a.audio_dir) if a.audio_dir else tts.run(script, out)
    # build the page
    page = (ROOT / "skillcraft/page.html").read_text()
    page = page.replace("__TIM__", json.dumps(tim, ensure_ascii=False))
    page = page.replace("__FONTS__", (ROOT / "docs/assets/fonts").as_uri())
    page = page.replace("__CORE__", (ROOT / "skillcraft/core.js").as_uri()).replace("__POST__", (ROOT / "skillcraft/post.js").as_uri())
    page = page.replace("__DUVIDA__", (ROOT / "skillcraft/duvida.js").as_uri())
    page = page.replace("__SCENES__", (proj / "scenes.js").as_uri())
    page = page.replace('get("theme")||"lime"', f'get("theme")||"{a.theme}"')
    if a.mascot: page = page.replace('document.body.className=window.THEME;', 'document.body.className=window.THEME+" mascot";')
    for f in proj.iterdir():
        if f.suffix in (".png", ".jpg", ".svg"): shutil.copy(f, out / f.name)
    (out / "page_run.html").write_text(page)
    n = int(tim["total"] * a.fps); shutil.rmtree(out / "fr", ignore_errors=True)
    procs = [subprocess.Popen([sys.executable, str(ROOT / "skillcraft/frames.py"), (out / "page_run.html").as_uri(), str(out),
             str(k), str(n), str(a.workers), str(a.fps), a.chrome, "1" if k == 0 else "0"]) for k in range(a.workers)]
    if any(p.wait() for p in procs): sys.exit("failed to render frames")
    subprocess.check_call([sys.executable, str(ROOT / "skillcraft/audio.py"), str(out)])
    mp4 = out / f"{proj.name}.mp4"
    subprocess.check_call(["ffmpeg", "-v", "error", "-y", "-framerate", str(a.fps), "-i", str(out / "fr/%05d.jpg"), "-i", str(out / "mix.wav"),
        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "19", "-c:a", "aac", "-b:a", "160k",
        "-af", "loudnorm=I=-16:TP=-1.5", "-shortest", str(mp4)])
    (out / "script.txt").write_text("\n".join(s["text"] for s in script["sentences"]) + "\n")
    print("pronto:", mp4)

main()
