# skillcraft: vertical explainer video generator with word-synced captions

Open source tool and agent Skill that turns a script and a few scene blocks into a 9:16 MP4 (short-form video for Reels, Shorts, TikTok, Stories) with narration, word-by-word captions and a progress bar. Python + Chrome + ffmpeg, MIT.

![skillcraft demo: four example videos](docs/assets/demo.gif)

**A script in, a 40 to 53 second video out.** Four real examples are included, each with real screenshots of the project it explains and numbers checked against the source:

| Video | Length | Sentences | Topic |
|---|---|---|---|
| [rewindcraft](docs/videos/rewindcraft.mp4) | 40 s | 15 | GitHub commit graph as a shareable card |
| [voxcraft](docs/videos/voxcraft.mp4) | 53 s | 14 | Read scripts aloud, one voice per character |
| [open source store](docs/videos/opensourcestore.mp4) | 45 s | 11 | 204 open source apps from GitHub Releases |
| [receita](docs/videos/receita.mp4) | 49 s | 11 | Four repos around the Brazilian tax reform calculators |

Landing page: https://craftlab-ai.github.io/skillcraft/ (source in [docs/index.html](docs/index.html)) · Part of [CraftLab AI](https://github.com/craftlab-ai).

## Native modes, one video each

The Skill also ships ready-made formats (see SKILL.md, "Native video modes"). One rendered example per mode, all in [docs/videos/](docs/videos/):

| Mode | Video | Topic |
| --- | --- | --- |
| dev question | [duvida-framework](docs/videos/duvida-framework.mp4) | What is a framework, "dev em 1 minuto" style |
| before/after | [tpl-antes-depois](docs/videos/tpl-antes-depois.mp4) | Manual vs automated work |
| top 5 | [tpl-top-5](docs/videos/tpl-top-5.mp4) | Ranked list |
| step by step | [tpl-passo-a-passo](docs/videos/tpl-passo-a-passo.mp4) | How-to |
| news in 30s | [tpl-noticia-30s](docs/videos/tpl-noticia-30s.mp4) | Python 3.14 release |
| myth vs fact | [tpl-mito-vs-fato](docs/videos/tpl-mito-vs-fato.mp4) | Side-by-side claims |
| book summary | [tpl-resumo-livro](docs/videos/tpl-resumo-livro.mp4) | Key ideas |
| news, cinematic | [muse-cine](docs/videos/muse-cine.mp4) | Meta Muse in Brazil, real credited screenshots |
| repo showcase | [repo-janela](docs/videos/repo-janela.mp4) | This repo in a browser window, narrated |

## Scenes

<p>
<img src="docs/assets/gallery/rewind-hook.jpg" width="120"> <img src="docs/assets/gallery/rewind-stats.jpg" width="120"> <img src="docs/assets/gallery/vox-voices.jpg" width="120"> <img src="docs/assets/gallery/oss-search.jpg" width="120"> <img src="docs/assets/gallery/oss-install.jpg" width="120"> <img src="docs/assets/gallery/rec-copilot.jpg" width="120"> <img src="docs/assets/gallery/rec-law.jpg" width="120">
</p>

Frames come straight from the example videos (see `docs/assets/gallery/`).

## How it works

1. Write `examples/<project>/script.json`: one entry per sentence of narration, each tied to a scene.
2. Write `examples/<project>/scenes.js`: scene blocks (`scene()`, `beat()`, `card()`, `an()`). `S0(i)` and `WT(i, 'word')` give the exact time a sentence or word starts, so visuals land on the spoken word.
3. Run the engine. It renders HTML/CSS frame by frame in Chrome (30 fps, 720x1280), mixes the voice with short sound effects, and encodes the MP4 with ffmpeg.

```bash
pip install -r requirements.txt
python3 -m playwright install chromium   # or pass --chrome /path/to/chrome; ffmpeg must be on PATH
python3 make.py examples/voxcraft --theme lime
# the mascot is off by default; add --mascot to show it
# out/voxcraft/voxcraft.mp4 + script.txt
```

Bring your own voice with `--audio-dir folder/` (one file per sentence: 01, 02, ...). The engine trims silence and estimates word timings. Captions always show the correct spelling, even when the audio needs a phonetic one. Without `--audio-dir` it falls back to edge-tts.

## Narration language

The narration language is configurable. By default the engine uses the edge-tts voice `pt-BR-AntonioNeural`, so the four example videos are narrated in Brazilian Portuguese. Set `"voice"` in your `script.json` to any edge-tts voice (for example `en-US-AndrewNeural`) and write the sentences in that language, or bring your own audio with `--audio-dir`. Captions follow the text you write.

## As an agent Skill

[SKILL.md](SKILL.md) defines the inputs (topic, audience, style, fact source), the outputs (MP4, narration script, post caption), the checks before delivery, and the rule that a human reviews the video before it is posted. The craft rules are in [docs/techniques.md](docs/techniques.md), including the audio pitfalls that real listeners reported (a "breathing" music pad, a percussive pulse, a falling-pitch pop repeated dozens of times).

## Repository layout

```
make.py            entry point
skillcraft/        engine: core.js, post.js, page.html, audio.py, frames.py, tts.py
examples/          4 working examples: script.json + scenes.js (+ screenshots)
docs/              landing page, techniques.md, gallery, example videos
scripts/           helper scripts
tests/             smoke tests for the example scripts
SKILL.md           agent Skill guide
```

## Privacy and limits

edge-tts sends the script text to Microsoft's voice service. Do not put secrets in a script. Scenes are JavaScript with no visual editor and no 3D hero objects. Example data from public profiles can go stale. Always listen to the full audio before delivery.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). License: MIT. Fonts: Plus Jakarta Sans and JetBrains Mono (OFL).
