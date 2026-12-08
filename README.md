# Review kit

Everything behind "How to review a journey", as used on G04C05ST1J3 (6 November 2026). Open `HOW-TO-REVIEW-A-JOURNEY.html` in a browser first: it is the method in one page, with the seat prompt ready to copy. The tools are read-only: they play a journey's share link and write files locally. Nothing writes to the CMS or the relay.

| File | What it is |
|---|---|
| `HOW-TO-REVIEW-A-JOURNEY.html` | The method on one page: steps, timings, what jumps out, the filter, lines that work, the seat prompt. |
| `page-template/` | `build.py`, `head.html`, `tail.html`: builds the private review page, its Markdown copy and the owner's file (section 7 below). `cards.example.py` and `body.reviewer.html` start a reviewer-led round (section 8). |
| `example-review/` | A small review folder the builder runs on. Copy its shape. |
| `worked-example/` | The finished owner file for G04C05ST1J3. |
| `walk.mjs` | The walker. It plays a share link in a headless browser, muted, and drives each applet through its bridge. It takes frames, logs every line, logs every TTS request (the record of what was spoken), times each act to the reply, and can record video. |
| `timing.py` | The timing pass: act-to-reply delays, vaults and snapshots left without a tap, and seconds and acts per applet, from a walk log. |
| `child_packet.py` | Contact sheets of 6 frames, labelled by time only, plus a neutral timeline, for the child pass. |
| `quad.py`, `pair.py` | Four frames on one image, for checking; two frames stacked, for a card. |
| `examples/` | The wrong-answer and idle maps from G04C05ST1J3. |
| `REVIEW-STANDARD.md` | The method, the filter, and Aswin's comments in his own words. |
| `SEAT-PROMPT-REVIEW-A-JOURNEY.md` | The one-message seat prompt for a walk review. |
| `SEAT-PROMPT-REVIEWER-LED.md` | The one-message seat prompt for a reviewer-led review: the reviewer plays, each pointer becomes a card. |

## Setup

- Node 20 or later, and Python 3 with Pillow (`pip install pillow`).
- Playwright comes with the relay tools. Point the walker at them: `export RELAY_TOOLS_DIR=/path/to/your/.tools`. That folder should hold `mcp-review-edit` with Playwright and its browsers, as the relay installer sets it up. If the browser is missing, run the installer again with `PLAYWRIGHT_BROWSERS_PATH` set to that folder.

## 1. Pull the graph

The walker needs the live graph to know the beats, the applets and the quiz answers:

```
node .tools/relay-call.mjs cms_get '{"path":"/v1/journey-composer/<journey-id>"}' > pull/live.json
```

The journey id is the UUID in the share link.

## 2. Walk

The main walk, at child pace:

```
node walk.mjs "<share-link>" play --graph pull/live.json --chip-wait 8 --max-min 40
```

The wrong-and-idle walk can run at the same time, in another folder:

```
node walk.mjs "<share-link>" play-wrong --graph pull/live.json --chip-wait 8 --max-min 45 --wrong wrong.json --idle idle.json
```

Each run folder gets:

| File | What it holds |
|---|---|
| `frames/` | A PNG every `--every` seconds (default 5), on every new line and on every applet step. Each name starts with the time, as in `0459s-157-quiz-...png`. |
| `walk.log` | Every line shown, every act, every state change, every stall (`BLOCK?`), every console error. It drops a line repeated in a row. After each child act, `REPLY` gives the seconds to the next new line, marked `SLOW` past `--slow`. |
| `video/` | With `--video`, the whole walk as webm. The proof for the design pass. |
| `net.log` | Every POST, including each `/voice/tts` request with its text and voice id, and each audio reply with its size. **This is the record of what was spoken.** It keeps repeats and shows silence where nothing was said. |

Flags:

| Flag | Use |
|---|---|
| `--graph <file>` | The live graph JSON. Default: `<out-dir>/../pull/live.json`. |
| `--think 5`, `--tap 2.2`, `--every 5` | Seconds before the first act, between later taps, and between tick frames. |
| `--chip-wait 8` | Seconds to leave chips untapped before tapping the first. |
| `--wrong <file>` | Wrong moves per gate, keyed `beat:step`. List the wrong moves first and the right move last, so the walk never stalls. See `examples/`. |
| `--idle <file>` | Hold a gate untouched for N seconds (`{"5.4:lay": 170}`) to hear the hint, the nudges and the hand-off. |
| `--skip-to <beat>` | Jump ahead with the Next arrow to an applet beat (`--skip-to 7.1`), a quiz beat (`--skip-to 6.1`), or the first quiz (`--skip-to quiz`). Use it for probes and after a dropped connection. Skipping uses TTS fast, so avoid running two skips at once. |
| `--max-min 40` | Stop after this many minutes. |
| `--video` | Record the walk as video in `<out-dir>/video`. |
| `--slow 2` | Seconds after which a reply is marked `SLOW` in `walk.log`. |

In the wrong map, the step ids, actions and arguments come from each applet's `app.js`. Look for the `{ id: '<step>', kind: 'gesture', action: '<act>' ... }` entries and their `expected()` answer.

The quiz screen changed on 6 November (lettered option buttons, a calculator, Previous and Next question). This walker handles it. It answers the first item of each quiz wrong on purpose and the rest right.

journey-kit minis give each step's right move through `auto()`, not `expected()`. The walker reads both (fixed 2026-11-24 on G06C07ST3J1); an older walker on such an applet waits out every hand-off. The end screen now says "Module Complete!" with a rewards panel; the walker stops on the rewards panel, since a mid-journey recap can also say "Module complete!".

## 3. Drive it by hand: cmd.txt

While a walk runs, write lines to `<out-dir>/cmd.txt`. The walker reads the file, runs each line, logs the result, and deletes it. Use this for a gesture step that the walker cannot drive on its own (a drag whose step has no expected answer), or to pick a particular chip:

```
bridge layPart {"part":"triangle","whole":"square"}
chip I agree with Spark
tap 640 400
shot after-drag
next
stop
```

| Command | What it does |
|---|---|
| `bridge <action> <json>` | Calls the applet's bridge, as a student act. |
| `chip <text>` | Taps the button with that name. |
| `tap x y` | A real mouse click at those page coordinates. |
| `type <text>` | Types into the chat box. |
| `key <text>` | Types on the keyboard. |
| `next` | Taps the Next arrow. |
| `shot <name>` | Takes a frame. |
| `state` | Logs the applet state. |
| `stop` | Ends the walk. |

A small watcher script can wait for a line in `walk.log` and then write the command. For example, this one picks the wrong Spark chip:

```
until grep -q "CHIPS.*agree with Spark" play-wrong/walk.log; do sleep 2; done; sleep 6
echo "chip I agree with Spark" > play-wrong/cmd.txt
```

## 3b. Timing pass

```
python3 timing.py play --slow 2 --hold 4
```

It prints three markdown tables: each act with the seconds to the reply (`SLOW` past `--slow`), each vault, snapshot or closing step that the journey left with no Next tap, and each applet's seconds and child acts. Older logs without `REPLY` lines work too.

## 3c. Leave the planned roads

The wrong map misses each gate the same way. Also probe, with `cmd.txt` or a wrong map: over-fill or over-shade where a count is built, then Check; a wrong tap on every choice, watching where the option travels; a right answer built in an unusual way, watching whether the board keeps it.

## 4. Read what was spoken

```
grep -o -E '^ *[0-9]+ POST [^ ]+tts \{"text":"[^"]*' play/net.log | sed -E 's/POST [^ ]+tts \{"text":"/ /'
```

The `voice_id` and `speaker` fields sit next to the text in each line.

Before you share a log, redact it. The share-link auth and session calls can carry tokens and a test student's id or email.

## 5. Child packet

```
python3 child_packet.py child-packet <video-start-s> <video-end-s> play:main
```

The two video times thin out the frames while the video plays. Add more walk folders as `<folder>:<prefix>`. Give the subagent only this folder, using the child pass prompt in section 2 of the standard. Add the video's narration to the timeline by hand: the walker cannot hear the video.

## 6. Check a frame, build a card image

```
python3 quad.py check.jpg f1.png f2.png f3.png f4.png
python3 pair.py card.jpg before.png after.png
```

## 7. Build the page and the owner's file

Lay out a review folder like `example-review/`:

| Path | What goes there |
|---|---|
| `cards/` | Card images, made with `pair.py` or copied from `frames/` |
| `page/cards.py` | `C = [ {card}, ... ]`, and for a reviewer-led round `SHORT`, `THEMES`, `START`, `OPEN_QUESTIONS` and `ORDER`. Every field is described in `page-template/cards.example.py`. Tags: `buckets`, one or more of `vcc` (VCC), `ds` (design system) and `story` (story/pedagogy); the old `vcd`, `ui` and `content` still read. Older reviews name the file `findings.py`, and the builder reads that when there is no `cards.py`. |
| `page/body.html` | The page sections, in the order the standard gives. `%%FLAGS%%`, `%%NEAR%%` and the other counts are filled in for you, `%%WRONG%%` is where `sections.html` goes, and `%%SHORT%%`, `%%THEMES%%`, `%%START%%`, `%%OPENQ%%` and `%%TABLE%%` come from `cards.py`. A reviewer-led round starts from `page-template/body.reviewer.html`. |
| `page/sections.html` | Wrong answers and idle, tropes one by one, words before they are taught, and the reduced flow. |
| `page/owner.json` | The owner file's name, the wording swaps that speak to the owner as "you", and the words that must not leak. |

```
python3 page-template/build.py example-review "G04C05ST1J3 Unit fractions: review"
```

This writes `page/review.html` (a whole page), `page/review.artifact.html` (the same page for an Artifact, without its own doctype and head), `<folder>.md` (the same review as Markdown, images linked from `cards/`) and the owner's file. It prints the card counts and any dashes or leaks it finds. The filters hide cards (`.card[hidden]{display:none}` is in `head.html`). `worked-example/` shows what a finished owner file looks like.

## 8. A reviewer-led review

The reviewer plays the build and sends pointers; each becomes a card as it arrives (REVIEW-STANDARD.md section 8, seat prompt `SEAT-PROMPT-REVIEWER-LED.md`).

```
mkdir -p <journey>/review-notes/review-<date>/{cards,page}
cp page-template/cards.example.py <round>/page/cards.py        # empty C, keep the field notes
cp page-template/body.reviewer.html <round>/page/body.html     # fill in the build under review
python3 page-template/build.py <round> "<KEY> <Title>: review"
```

Publish `page/review.artifact.html` and republish the same file after every pointer, so the link stays. Save each screenshot or sketch the reviewer sends into `cards/` and point `img` (and `img2`) at it. When the reviewer says the review is complete, fill `SHORT`, `THEMES`, `START` and `OPEN_QUESTIONS` and build once more.

## Pitfalls

- Fetch large docs in chunks with `get_doc`: follow `next_offset` and write to a file, not a pipe.
- If a walk loops on a screen, stop it and probe with `--skip-to`. Do not wait out `--max-min`.
- Check every child-pass claim against its frame. The timeline can carry hidden page text, and a blank board can be an applet still loading.
- Check every rule id against the law you fetched before publishing.
- Watch the walk video, or a short clip, before calling a motion or reveal finding: stills catch transitions mid-way (two of G06C07ST3J1's first claims were frames caught mid-animation).
- If the page has filters, make sure they hide cards: `.card[hidden]{display:none}`.

## Contributing (stewards)

This repo is the shared copy of the journey review standard and toolkit. Stewards with write access can update it directly.

- Change the standard in `REVIEW-STANDARD.md`, and keep `HOW-TO-REVIEW-A-JOURNEY.html` and `SEAT-PROMPT-REVIEW-A-JOURNEY.md` in step with it.
- Say in the commit message what changed and which journey review taught it.
- The relay law always wins. Where a filter item now has a rule, cite the rule id and re-read it with `get_doc` - do not copy the rule text here.
- Never commit walk logs or pulled graphs. They can carry tokens and a test student's email (see `.gitignore`).
- Copy law: hyphens only, never em or en dashes.
