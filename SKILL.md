# Skill: vertical explainer video (skillcraft)

Turns a technical topic into a short 9:16 MP4 with narration, word-by-word captions and short sound effects (no music). A human reviews the video before anything is posted.

## Inputs
| Input | What it is | Example |
|---|---|---|
| topic | the subject in one sentence | "how to generate the rewindcraft card" |
| audience | who watches and what they already know | beginner developers |
| language | narration language and edge-tts voice (`voice` in `script.json`) | `pt-BR-AntonioNeural` (default), `en-US-AndrewNeural` |
| style | visual theme of the engine | `lime` (light) or `neon` (dark) |
| fact source | where each number and command was seen | repo, README, site, real terminal output |

## Outputs
1. MP4 9:16 (`out/<project>/<project>.mp4`)
2. Narration script (`script.txt`)
3. Post caption (short text, promises nothing the video does not show), written separately and shown together with the video

## Steps
1. Collect the facts at the source. Note where each number, command and name came from.
2. Write the script: one step per scene, short sentences (up to 15 words), a hook in the first one. See `docs/techniques.md`.
3. Create `examples/<project>/script.json` (sentences + scene) and `scenes.js` (scenes with `scene()`, `beat()`, `card()`, `an()`, `TICKS`, `WT()`). Use `examples/rewindcraft` as a model.
4. Run `python3 make.py examples/<project> --theme lime`. The mascot is off by default; add `--mascot` to show it.
5. Run the checks below. Fix and run again.
6. Hand it to a human for review: MP4, script, post caption, and the list of what was checked and what was not.

## Native video modes
Skillcraft ships three ready-made formats, each with examples under `examples/`. All of them run with `python3 make.py examples/<dir> --theme lime|neon`.

**Dev question (`examples/duvida-*`)** — the "dev em 1 minuto" format: persistent question headline, colored-keyword answer beats, mac-style code cards, diagram boxes, packets and chips. The helpers live in `skillcraft/duvida.js`, which `make.py` loads automatically after `core.js` as `window.DUVIDA`: `Q()` (headline beats), `codecard()`, `dbox()`, `tagx()`, `arrow()`, `pkt()`, `typeFx()`. Examples: `duvida-framework`, `duvida-git`, `duvida-frontend`.

**Content templates (`examples/tpl-*`)** — six formats for general topics: before/after (`tpl-antes-depois`), top 5 (`tpl-top-5`), step by step (`tpl-passo-a-passo`), news in 30 seconds (`tpl-noticia-30s`), myth vs fact (`tpl-mito-vs-fato`), book summary (`tpl-resumo-livro`). Copy one, swap the facts, keep the timing. `examples/muse-cine` shows the news-in-30s template in a cinematic variant with real, credited screenshots embedded as base64.

**Repo showcase (`examples/repo-janela`)** — browser-window frames with the repo URL bar, a moving cursor, and real screenshots of the repository (home, README pan, About card with link and license). Screenshots are embedded as base64 in `scenes.js`; recapture them when the repo changes.

## Checks before delivery (all required)
- Every number, command, name and URL in the video matches the source. Example data about another person comes from a public source and is said to be an example. Data that changes (live counts) carries the date it was read, or is recalculated before rendering.
- Listen to the whole audio: pronunciation of acronyms and names, pauses, volume of effects against the voice.
- Sample frames: one per scene, plus every scene change and the last one. Look for cut-off text, overlap, elements off screen, stuck captions.
- No logo, character or text copied from third parties. Mascot and art are original.
- Privacy notice: the edge-tts voice sends the script text to Microsoft's service. Put no personal data or secrets in the script.
- Describe only what the project does today (real README, UI and behavior).

## Review and posting
The person who asked for the video reviews everything first. The engine never posts. Posting is a person's decision, on each network.

## Known limits
- Scenes are written in JavaScript (there is no visual editor).
- The edge-tts voice is the most robotic part of the pipeline. Replace the `s{i}.mp3` files with another voice and keep the word timings, or re-estimate the timings per sentence.
- No 3D objects or complex illustrations: use vector/CSS or real screenshots.

## Audio
Before delivery, read the "Audio pitfalls" section in docs/techniques.md (no pad, no beat, no pop with falling pitch, no repeated whoosh, ding only 1 to 3 times) and ask the user to listen.
