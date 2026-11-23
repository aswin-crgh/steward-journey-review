> Shared copy, 6 November 2026. File paths in it that start with `review/` or `.scratch/` are on Aswin's machine; the tools they name are in this kit (see README.md).

# Journey child-walk review: the standard

Built from two runs on 2026-11-04 and 05: G05C02ST4J1 (owner Divyanshu, 39 comments from Aswin) and G04C05ST1J1 (owner Kapil, 8 comments, after the first set was applied).

Sections 1 and 2 are prompts to paste. Section 3 is the filter every finding goes through. Sections 4 to 6 are the output and the mechanics. Section 7 holds Aswin's comments in his own words.

These are calls made on two journeys, so check each against the journey under review. Rules are read fresh each time, never from this file.

**Re-seat, 2026-11-06.** The law dated 2026-11-05 took in most of section 3. Where a filter item now has a rule, its id is given in brackets, and a finding against it is a Breach, not "Aswin's direction". Re-read each of those ids with `get_doc` before citing it.

---

## 1. The prompt to paste

Fill in the three brackets.

```
Review this journey as a child would meet it.

Composer: [composer link]
Share: [share link]
Grade: [the journey's own grade]

Do not assume its key. Establish it from the live graph or its title, then read
journey_status, allocations and feedback_list for that key. Find the owner's rulings there.
Read the KG objective and the book pages for it. Read the rules fresh with get_doc.
Nothing goes to the CMS or the relay, and nothing goes to seat_feedback without my OK.

Walk it three ways, and follow review/standard/REVIEW-STANDARD.md:

1. As a child in that grade, speech flow and visual flow together. Look for anything
   confusing or ambiguous, anything out of place, anything redundant or tedious, anything
   that does not connect, and any reply that could have been "sweet" or "oops". A fresh
   subagent does this pass, seeing only frames and spoken lines, with no rules or config.

2. For cadence: the relay rules on teaching flow, arc and Max and Spark voice, and pacing:
   where things need more time to register, and where they are too slow for this age.

3. The config: the journey graph and the applets.

Run every finding through the filter in section 3 before it goes on the page.

Output: one private artifact page, one card per flag or near flag, with the screenshot, why
it seems wrong, a possible fix, and the status and tag from section 4. State what was not
covered. Then a standalone HTML file for the owner, as in section 5. Copy law: hyphens only.

Done is the artifact link, the file, and a short list of the top findings.
```

---

## 2. The child pass prompt

Give this to a fresh subagent, with the packet from section 6. Never give it rules, config or memory. It must not know the applet step names.

```
You are reading a recorded lesson as if you were a Grade [N] child in India, about [age]
years old, with English as a second language. A tutor called Max speaks and an interactive
board changes. Judge only what the child hears and sees.

Read only [packet folder]: timeline.txt and the contact sheets. Do not open anything else
in the project. Write nothing except the report file. Hyphens only, never em or en dashes.

Walk it in time order and flag, as the child:
1. anything confusing or ambiguous (a word you would not know, "this" with no clear
   referent, a board that does not show what is being said, unclear what to tap)
2. anything that seems out of place
3. anything a tad too redundant, or a tad too tedious
4. anything that does not connect (why am I doing this now, a jump in objects or words, a
   word changing for the same idea)
5. any reply that says too much where "sweet" or "oops" would have been enough

Also say what felt good, and at the end what a child would understand and would not.
Flag near misses as well as clear problems. Do not invent problems to fill a list.

For each flag give: time, sheet or frame, what the child hears, what the child sees, what
the child would think in plain words, flag or almost, and one fix. There is no sound and
motion is only seen as stills, so do not judge tone, and say when a still may be mid-animation.

Say exactly which time ranges you saw closely, skimmed, or read only as text.
```

---

## 3. The filter

### What belongs on the page

1. **Only what a seat and human can fix.** Anything engineering configures gets at most one line tagged "engg fix".
2. **Check whether it can be configured before calling it a platform limit.** Trace it through the live graph, `types.ts` and the tutor source. Three things filed or nearly filed as platform were config: spoken quiz feedback, tap to advance, the recap board title. The skipped greeting seen in scripted share-link walks played in Aswin's own play of G04C05ST1J4, so confirm a skip by a real play before filing it.
3. **Do not read too much into things.** A pattern like "first option gets 3 of 5" or a few seconds waiting for water to fill is not a finding.
4. **Weigh it against the journey's goal.** A misconception that is not primary here, or is almost a recall, needs no Spark trap.
5. **Do not flag video length alone.** A full video with a competent teacher can earn its time. Flag what comes after it.
6. **The human must be able to use it.** Checks that do not help the human in the journey are not cards (the snapshot comparison was removed for this). Process the seat handles anyway is not a card either (conformance timing). A watermark in a source video is fine.
7. **Check a finding against its frames before publishing.** Both runs corrected claims this way. Silence on a card from Aswin is not approval.

### Words

8. **Lock one word.** Check the book and the KG, then name one word, with no alternatives. Examples: "took" (G5, book p.24), "parts" over "bands", "cover" (G4, KG's own test). [`plan-spine-11`, `voice-cpa-02`]
9. **Do not bring in a new word unnecessarily.**
10. **Book questions keep their words.** If a question is from a corpus, keep it, even "suitable" or "compare using < or >". Reword only what the seat generated. Find out which before flagging. [`check-items-03`]

### Voice

11. **The visual carries the information.** No saying the same thing again in the same or slightly different words: the Mojo Jojo problem. Count how often the key idea is spoken. [`voice-max-03`]
12. **Simple replies:** nice, good, sweet, with no long lines. [`voice-max-03`, `voice-applet-03`]
13. **Reply without revealing the answer.** Do not give the reason and then ask for it.
14. **Crispen parallel statements into one:** "Both whole bars have 8 pieces. Friend one took 2. Friend two took 5." [`voice-max-02`]
15. **Quick recalls run by themselves,** with a single word or a 2-3 word phrase per item.
16. **Drop lines that tell the child what they achieved,** such as "Now, you understand the rule." [`voice-max-03`]
17. **Promise what comes next in accurate words.** "Next, I'll bring the rule in for you to fill the blanks, to really lock our learning in." [`shape-arc-08`]
18. **No question where no answer is expected.** Say it as what comes next: "Let's explore what happens when each half is folded again." [`voice-cpa-04`, `voice-applet-06`]

### Flow

19. **When the last act is done, the exploration can end.** Do not re-consolidate, and do not recall the video after it. [`voice-applet-07`]
20. **After a video, a snapshot applet** summarises it and maps its new terms to the book's terms. After that, avoid the video's terms. [`shape-node-09`]
21. **A line about something in an upcoming video** can be a simple watch and learn card.
22. **Prefer one tap and an animated count** over tapping each piece. [`applet-play-23`]
23. **Reveal a fraction from the count:** how many in the whole gives the bottom number, how many taken gives the top, then call attention to the fraction. Change the earlier build-up if needed, to reduce load and length.
24. **After 2 misses, guided handling:** the answer with its reason, and the child asked to make the move; after one more miss, the tutor makes it with a finger. A gate with few choices may set `wrongLimit: 2` [`voice-applet-04`, `voice-applet-05`]. Aswin's earlier call was a flow-on with a callout (G04C05ST1J1); the law now says guided handling, so cite the rule.
25. **Takeaways run in teaching order:** the rule, then the sign.
26. **Snapshots and vaults need a conclusive "keep in mind" line and a meaningful visual.** They are not end-screen effects for a long sequence. [`applet-trope-02`]
27. **Recap rows cannot know who acted after a hand-off.** Claim what is always true: "We explored". [`shape-arc-03`]

### Scaffolds and visual state

28. **Finger on any first-time or tutor-driven tap,** with screen text such as "Friend 1's share". The hand-off line goes alongside the finger. [`applet-play-13`, `applet-play-25`, `applet-design-15`]
29. **Two targets:** move the hand twice, resting at the first then the second, then fade it. Timing need not sync with the voice.
30. **Use the tap hand at every instance that calls for it,** correctly positioned.
31. **Configure the tap-to-advance message** on any beat that waits on a tap, including after a video. To keep new terms up, hold them until the child taps. [`applet-play-03`]
32. **Enable a button at 0s when Max names it,** so it does not look pale. [`applet-pace-03`]
33. **Focus states.** Normal: focus and faded pieces. Defocused from the whole asset: those become faded and off. If everything looks faded, the share looks lost.
34. **Point with an arc arrow** from the focus pieces to the number, not a floating "top number" label.
35. **If the bubble covers an answer, first check whether the buttons can move,** for example above the visual. A caption over part of an asset that stays recognisable is an accepted exception (G04C05ST1J4): flag it only when it hides what the child must read or act on.
37. **A trap can be Max's reply to Spark's claim,** with one short line, rather than its own beat after the answer.
38. **Do not call a fraction a "name".** Say what it is of: "one half of the small square, one-fourth of the big triangle".
39. **Wrong replies:** "Not yet. Look at the bottom number."
40. **Spark owns the resolution.** After Max and the child settle Spark's claim, Spark says one short line of their own ("Four quarters, not two!"), as a journey beat after the applet. A credit line that reports Spark's guess in the third person is not a close. No rule asks for it yet (law gap). (Aswin, 2026-11-06, G04C05ST1J3)
41. **Terms before they are taught.** Build a table from the TTS log: each term, when it is first said, when it is first shown or taught on the board. Flag a word said before its board, a word the video brings in that Max never maps, and a second name for the same thing. [`voice-cpa-01`, `voice-cpa-02`] (Aswin, 2026-11-06)
42. **Propose a reduced flow.** Every review carries a section setting today's beats against a trimmed spine, with the seconds saved from the walk, keeping every checkpoint and the key-ideas beats. Look for the same act repeated (fills, demos), quizzes that repeat a case just shown, and re-teaching after the last act. (Aswin, 2026-11-06)
43. **Tropes, one by one.** List every trope instance: placement, branded line as written (tropes.js `brandedLine`), the setup line around it, and the keep-in-mind line after a snapshot or vault. Reworded or extended branded lines are findings; a missing math-trap card is not, when Max's question and Spark's claim carry the trap. [`applet-trope-02`, `applet-trope-07`] (Aswin, 2026-11-06: "note for trope use too")
36. **A cut sheet told to fold:** join the parts back with no split, or use a fresh sheet.

### Where the config answers are

Re-trace these on uat-new before citing them.

| Want | Field | Note |
|---|---|---|
| Spoken quiz reply | `explanation`, `wrongAnswerResponse` ("Feedback", "Response if wrong") | For an mcq, `optionResponses` is not spoken (`quizGrading.js`, `buildFeedbackLines`) |
| Max reads the question | `quizSpeakQuestion` | Off by default, and every quiz beat must set it true [`voice-speak-04`]. It reads the prompt as written, so the prompt is in words and notation goes in `explanationImage` |
| Hold a screen for a tap | `advanceOn: tap`, `advanceAfterDialogue` | `advanceAfterSeconds` is 0 on a tap beat, 1 elsewhere [`applet-pace-03`, `applet-play-03`] |
| Gate help | `speakerInput.userInputHint` | Every gate has one, or on the last try Max says the answer [`shape-chips-14`] |
| mcpsim beat dialogue | empty or Spark's | Never Max's; his opening is in the applet [`fact-schema-04`] |
| Recap or objectives heading | `objectivesTitle` | Unset, a beat `title` showed on G04C05ST1J1. Mid-journey recaps showed "Module complete!" on G05C02ST4J1 |
| Where Max stands on a recap | `stage.placement` | Tutor default for recap is chat. Effect on the bubble not yet tested |
| Idle | `idleTimeout` above 0 | `applet-pace-04`, since 2026-11-04 |

---

## 4. The card

Every card has: an id that stays stable, beat and time, a title, what Max says, the screenshot, why it seems wrong, a possible fix, the rule ids in full (`all-core-03`), and the proof.

Keep ids stable once comments exist, because threads anchor to them.

**Severity:** flag, near flag.

**Status**, one per card:

| Status | Means |
|---|---|
| Breach | Against a rule, with no ruling found in the relay logs |
| Ruled, still bites a child | The owner ruled it, and it still hurts here |
| Config gap | A field exists and is not set |
| Aswin's direction | Follows the rule today, and Aswin wants it otherwise. Rare since 2026-11-05: most of his calls are now rules |
| No rule covers it | A real child problem the law does not reach |
| Unproven | Seen once, or the cause is not traced |

**Tag:** journey fix, pattern, law gap. Name patterns shared with another journey as candidates only.

---

## 5. The outputs

**Private artifact page, in this order:**

1. The short version: blockers or none, the main problem in two sentences, counts.
2. Where to start, in fix order.
3. Who is doing something and when: a timeline of child acts. Script taps come at a set pace, so say that.
4. A pacing table: needs more time, too slow, fine.
5. A "sweet or oops" table: each long reply and what it could be.
6. What worked. These are worth keeping through any rework.
7. At the end, a child would understand, and would not.
8. Cards with filters, by severity, status, tag and pass.
9. What this could change beyond the journey.
10. What this could not see.

**Standalone file for the owner:** one file with the images inside, in `review/packets-to-send/`, one per owner, never combined. Speak to the owner as "you". Remove review notes, other people's journeys, internal file paths and the comment history. Check it for leaks before sending. Artifact sharing stays with Aswin, from the page's Share menu.

**Always state what was not covered:**

- This is not a real child. The child read is hypotheses.
- Voice not heard: runs are muted, and timing comes from the screen and TTS logs.
- Stills, not motion.
- Script taps, not fingers. Say where real taps were tried.
- One theme and one size.
- Share link only, not a signed-in student.
- Rulings seen only through the relay logs, not the owner's rulings files.
- Fixes are not played.

---

## 6. Mechanics

**Set up.** Work in `review/<key>_<version>/` with `pull/live.json`, `applets/`, `kg/`, `config/`, `play/`. Pull with `relay-call cms_get`, and download applets with `--save`. Bring zips into their own folders.

**Walk.** `node walk.mjs <share-link> <out-dir> --graph <live.json> --chip-wait 8 --max-min 40` (walk.mjs in this kit)

| Flag | Use |
|---|---|
| `--think 5`, `--tap 2.2`, `--every 5` | Pace of first act, later taps, tick frames |
| `--wrong <json>` | Wrong answers per step, drawn from the applet's own actions |
| `--idle <json>` | Hold a step untouched to hear the nudges and hand-off |
| `--skip-to <beat>` | Jump with the arrow. It trips the TTS limit if overused |
| `--quiz-right` | Answer quizzes right |

The host quiz screen changed on 2026-11-06 (lettered option buttons, a calculator, Previous and Next question). walk.mjs in this kit has the fix: it clicks options by role and letter, times the quiz on its own clock, and `--skip-to <quiz beat>` (or `quiz`) stops at a quiz. The older walkers loop on Previous and Next question.

Key the wrong and idle maps by beat and step (`3.1:r1`), because step ids repeat across applets. walk.mjs in this kit does this.

Run three walks: main, wrong and idle, then short probes for specific claims. A whole walk takes 11 to 17 minutes. Two walks can run at once, but not their fast skips: TTS is limited to 60 a minute.

**Proof.**

- `net.log` holds every TTS text and audio size. It is the authority on what was spoken, because the walk log can miss a repeated line.
- Use a real mouse probe where a tap target matters (`tap x y` in the walk's cmd.txt clicks the page at those coordinates).
- That probe also logs session traffic, and the log holds an access token and the test student's email. Redact them straight away.

**Child packet.** `child_packet.py` in this kit makes contact sheets of 6 frames with a timeline. Use it. Kapil's run sent 178 single frames, and the subagent saw only 74 after an image limit and took 47 minutes. Rename frames so step ids do not leak.

**Checks.** Compare applet dialogues with the journey's snapshot only if it helps a person. Count words over 16, praise words, notation, and how often the key idea is said.

**Comments.** Read them with `ArtifactComments`. Threads not sent to Claude cannot be replied to or resolved, so say which stay open.

---

## 7. Aswin's comments, in his words

### On G05C02ST4J1

| Card | Comment |
|---|---|
| 3, tap a pale button | possible fix is set enable tap at 0s instead of 1s |
| 8, demo share | I think this is intended as an FTUE. explicit finger tap for tutor-driven tap will be a better fix. and a screen text "saying friend 1's share" or so |
| 10, share disappears | at normal there are focus and faded pieces. at defocus from the whole asset, we should have faded and off. currently when friend 1 is defocussed, everything looks faded and that's wrong. |
| 11, told six times | let the visual carry the information, it need not be spoken repeatedly. I like to think of this as bubbles as mojojo instance - saying the same thing over and over again, in the same and slightly different words - it is not helpful. |
| 12, which bar | crispify the learning. both whole bars have 8 pieces, friend one picked n, friend two picked m |
| 15, write a share | how many pieces in the whole revealing 8 as bottom number, and how many picked as revealing the top number. and calling attention to the fractions they form here. This means the earlier build up might need to change, and reduce the cognitive load and length |
| 16, counting eight | I prefer one tap and sequence of visual animated count directly |
| 18, labels | check if picked, took, selected, chosen - you have the study and the book, lock on 1 |
| 19, top number labels | It will serve better with an arc arrow from the focus pieces to top instead of the label "top number" |
| 23, hand-off lines | alongside the tap finger for ftue scaffold |
| 24, no Spark | not the primary goal in this journey, not a primary misconception in this journey... this is almost a recall, no? |
| 25, two friends | ideally, this should be a simple watch and learn card as the reference is to two friends in an upcoming video |
| 26, long video | it's useful to go through the full grind with an animated sequence and a competent teacher teaching the same thing. |
| 27, video terms | add a snapshot applet after the video summarising the video, and mapping the new terms in the video to the terms we are using in the journey per the book reference |
| 30, 34, tap after video, new terms | advance tap message to be configured for this beat. use tap the blue button tap advance message to retain this on screen till the child does the tap |
| 31, no call back | add a summarising snapshot applet after the video with the mapping of terminology |
| 32, hand position | move the hand (timing need not sync) twice resting at top then bottom, then fade out the hand |
| 33, tutor takes the act | use the tap hand at both instances, correctly positioned |
| 36, write the rule | how about "next, I'll bring the rule in for you to fill the blanks, to really lock our learning in..." |
| 37, rule five times | the blanks filled can end this exploration, need not re-consolidate |
| 38, the video says | avoid video terminology, since it has already been mapped in. We need not recall the video after the fill in the blanks!! |
| 43, fill beakers | how about a segue "looking at this in different ways helps - let's think of parts of beakers being filled next." |
| 44, signs recall | this should happen automatically, but quicker and crisper, maybe even a single word or 2-3 word phrase instead of full sentences. the visuals do the content communication |
| 45, bubble over answer | silly check - could we move the buttons up above the beakers for this? |
| 46, 50, bands | bands is introduced unnecessarily, yes. all beakers can also be 'parts' instead of bands |
| 48, reason then ask | reply without revealing answer. crisper replies |
| 49, praise | simpler feedbacks - nice, good, sweet, etc. without long lines... remember the visual is doing the communication! |
| 52, two reds | instead - after 2 misses, should it autoflow with an explicit callout explanation? |
| 53, waiting for water | I don't think this feedback is needed |
| 54, you understand | drop that line. also the order of takeaway should be rule and then sign, no? |
| 55, wrong answer clue | configure wrong answer feedback, and configure tutor to speak the questions. |
| 56, quiz replies | needs to be configured! quiz type has the option for voice feedback! |
| 57, 61, quiz words | questions might be derived from books, it is okay to retain original words, unless they were 'generated' at seat... if it is from a corpus, no change |
| 59, 60, quiz controls, clock | this is a node type that engineering will configure... I think you should look at only feedback that a seat + human can fix, not engg platform side |
| 62, first option | this is reading too much into things... not relevant, no? |

### On G04C05ST1J1

| Card | Comment |
|---|---|
| N1, cut then fold | or join them back in without splitting |
| N2, recap credit | since applet does not have information on child did or tutor did, make the recap claim 'we explored' rather than you folded |
| N4, closing question | no question where we do not expect an answer, phrase differently too... something like - let's explore happens when each half is folded again... |
| N5, stray label | this might have been to an older board rule that says text cannot be completely faded away and can only be defocused, which is fixed now |
| N6, snapshot | for all snapshots and vaults - a conclusive line to 'keep in mind' and a meaningful visual are needed. they are not simply end screen tropes for a long sequence. |
| N7, watermark | this is okay. that is the source video |
| C1, conformance | well, the seat would do this by taking the approved throwaway before main publish, anyway no? |
| C2, snapshot check | confusing, does not help human in journey |
| N15, after 2 misses | Yes, autoflow |

### On G04C05ST1J4

| Card | Comment |
|---|---|
| Sweet or oops, 6.1 wrong | Not Yet, Look at the bottom number |
| K20, Spark's question | also, the idea that 1/2 of a square and 1/4 of a triangle as a 'name' is ambiguous. find a cleaner solution for this |
| K17, caption over the board | this need not be fixed, this is okay as an exception, as the asset is still cognizable behind the caption |
| K7, trap after the answer | max's response to spark itself can be trap, without such a long establishing line... |
| K4, welcome never plays | When I played it, I heard these lines said... |

### On G04C05ST1J3 (mid-run asks, 2026-11-06)

- "note for trope use too"
- "watch for - spark acknowledging resolution from max and user"
- "and using terms before they are taught"
- "also, look for how the journey flow can be 'reduced' as there is some redundancy"

### The notes passed between the sessions

The 31 notes from the first review are in `review/G05C02ST4J1_v66/page/comments-extract-for-other-reviews.md`, with the traced field names. Section 3 folds them in.

### The original ask

> walk this as a child who is getting into grade 5, both the speech flow and the corresponding visual flow. pay attention to whether anything is confusing / ambiguous, anything comes up that seems out of place, anything is a tad too redundant or, on the flip-side, a tad too tedious, anything that does not connect in a congruent learning flow, anything that could have ended as "sweet or oops" which is speaking too much right now. then run another pass with cadence to relay rules primarily around teaching flow and arc and max/spark voice, and pacing - where things need more time to register and where things are too slow for this age. then run another pass at the config code. record every finding that is a flag or almost flag as a visual screenshot with remarks, say in an html file or a doc. remarks - why things seem wrong and what a potential fix is.
