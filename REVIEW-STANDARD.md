> Shared copy, 6 November 2026. File paths in it that start with `review/` or `.scratch/` are on Aswin's machine; the tools they name are in this kit (see README.md).

# Journey child-walk review: the standard

Built from two runs on 2026-11-04 and 05: G05C02ST4J1 (owner Divyanshu, 39 comments from Aswin) and G04C05ST1J1 (owner Kapil, 8 comments, after the first set was applied).

Sections 1 and 2 are prompts to paste. Section 3 is the filter every finding goes through. Sections 4 to 6 are the output and the mechanics. Section 7 holds the reviewers' comments in their own words: Aswin's on four journeys, a human reviewer's document on G06C07ST3J1, and a reviewer's plays in December 2026. Section 8 is the reviewer-led review: the reviewer plays, and each pointer becomes a card.

These are calls made on two journeys, so check each against the journey under review. Rules are read fresh each time, never from this file.

**Re-seat, 2026-11-06.** The law dated 2026-11-05 took in most of section 3. Where a filter item now has a rule, its id is given in brackets, and a finding against it is a Breach, not "Aswin's direction". Re-read each of those ids with `get_doc` before citing it.

**Design and timing, 2026-11-24.** G06C07ST3J1 was reviewed twice: by Claude with this kit, and by a human reviewer in their own play, with a review document of 33 pointers. The two found almost entirely different things. Of the human's 24 visual-design and UI findings, Claude's walk found one; of Claude's 18 content and story findings, the human found eight. The walk could not see motion, easing, reveal order or component states, and had no threshold for a slow reply. So this standard adds a design pass and a timing pass (sections 1, 3 and 6), probes that leave the planned roads, and a bucket on every card. Many of the new filter items have no rule yet: a finding against one is "Reviewer's direction" or "No rule covers it" until the law takes it in.

**Reviewer-led reviews, 2026-12-08.** Two journeys were then reviewed the other way round: the reviewer played each build and sent pointers one at a time, mostly as annotated screenshots and sketches, and each became a card the moment it arrived (G07P1C08ST5J1 in two rounds and G05C02ST5J2: 46 pointers). That way of working is section 8. The cards now carry the reviewer's three tags, VCC, design system and story/pedagogy, in place of visual design, UI and content (section 4), and what the reviewer kept coming back to is filter items 72 to 91.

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

Walk it three ways, then read it two more ways, and follow REVIEW-STANDARD.md:

1. As a child in that grade, speech flow and visual flow together. Look for anything
   confusing or ambiguous, anything out of place, anything redundant or tedious, anything
   that does not connect, and any reply that could have been "sweet" or "oops". A fresh
   subagent does this pass, seeing only frames and spoken lines, with no rules or config.

2. For cadence: the relay rules on teaching flow, arc and Max and Spark voice, and pacing:
   where things need more time to register, and where they are too slow for this age.

3. The config: the journey graph and the applets.

4. Design: each board as a designed surface. Where things sit (header, main area, footer), the
   state of every card and slot, sizes that hold, the order things appear in, how attention is
   drawn, and what carries from one board to the next. Use the walk video, not only stills.

5. Timing: seconds from each child act to Max's reply, whether the board is complete before the
   voice starts, and whether the journey moves on by itself after a vault or snapshot.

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

### Design and timing (from G06C07ST3J1, 2026-11-24)

These came from a human reviewer's own play. Each is a direction until the law or Content Canvas takes it in; cite the nearest rule where one exists.

44. **One layout for every board.** Header: the title, the context, the question or the concluding idea. Main area: the key visual, including text used as a visual (a definition, a rule). Footer: conversational and instructional text. A rule or conclusion never sits in the instruction band. [nearest: `applet-canvas-02`; tension with `applet-play-20`, which keeps the question off the board]
45. **Build the board with the voice.** Count the beats of information in a line and give each its own highlight. "4/4 makes one whole. So, 7/4 is three quarters beyond 1." is two beats: light 0 to 1, then the three past 1. [`voice-max-02`]
46. **Group parts under what they make.** Unit fractions sit close under their own circle; the whole and the part then slide down and meet as the mixed number.
47. **Carry the object across a segue.** What the next question is about moves out of the last board (9/4 lifts out of the bin to the centre with Max's question, then rises to make room for Spark's circles). Never replace the board and leave a line pointing at nothing. [`applet-play-21`]
48. **The board is complete before the voice.** Bring a setup in at once (cards with their bins, circles with their Check button); only labels arrive with their words. [`applet-pace-03` is the nearest]
49. **Attention is a size pulse.** A target stays solid and grows and shrinks slightly; it never blinks out. No red rings for attention: red is the wrong colour. [`applet-canvas-10`, `applet-play-12`]
50. **Cards have states.** Elevated when it can be moved, flat on the surface once placed or when it cannot be moved; a slot takes its card's shape and size. A sorting task uses cards, not option buttons. [`applet-play-12`]
51. **Containers hold their size.** Bins and boxes are sized for the most they will hold and never grow as content goes in. [`applet-design-16`]
52. **A wrong pick stays where it was tapped.** It turns red in place; only a right answer travels to the slot. A yes-or-no question is two choices, never a fill-in. [`applet-play-12`]
53. **The child's own marks survive Check.** Never redraw the child's shading or placement with the applet's own picture when judging it.
54. **A count that overshoots gets a reply.** Shading eleven quarters for nine is a wrong try like any other. [`voice-applet-04`]
55. **Reply at the act.** Max's reply starts within about a second of the child's act; more than 2 seconds reads as no reply. Measure it (section 6). [`applet-play-26`]
56. **Hold what is worth keeping.** After a vault or snapshot the beat waits for a tap; the worked example stays on screen into the child's turn; an instruction stays until the child's first act. [`applet-play-03`]
57. **Characters stay for their idea.** Spark stays on stage from the claim to the resolution, and is introduced before the first claim. [`voice-spark-01`, `voice-cpa-10`; the on-stage part is a law gap]
58. **No question for what is already known.** If the fraction has been named three times, do not ask "Which fraction is it?" on the way to the wholes. [`voice-applet-06`]
59. **Goal rows are phrases, one per idea, with a breath between them** (about 1.5 to 2 seconds; the runner's pace is a platform setting).
60. **One name for the blue button,** as the law words it, on every tap beat. [`applet-play-03`]
61. **Recap rows say what the voice says**, in general terms, true on every road. [`shape-arc-03`]
62. **Do-and-learn says nothing when the whole journey is doing.** Drop the trope rather than voice it. [`applet-trope-07` holds wherever a trope does play]
63. **A word that points has its target lit.** When a line says "this", "there" or "right there", what it points at is on the board and highlighted as it is said. Spark's "It says nine right there" over nine circles with no 9 on them fails. [`voice-spark-01`; law gap]
64. **A trope's badge lands with its idea.** The twist, snapshot or vault badge appears where that idea lands, not when the applet opens. The Math twist badge at 9.1 came before the twist. [`applet-trope-02`]
65. **Max's bubble has a safe zone.** No board content sits where the caption bubble appears; a rule box half under the bubble is a layout fault, not a caption choice. [`applet-design-16`; Content Canvas gap]
66. **The vault or snapshot shows the child's own case,** in the words that were spoken: never a new example or a new label at the moment of keeping. [`applet-trope-02`, `voice-cpa-02`]
67. **Colour roles hold across applets.** Once a colour means something (orange the whole part, blue the fractional part), it means that in every applet of the journey, and red means only wrong. [`applet-visual-02`]
68. **The child starts what they watch.** A fill or build the tutor runs while narrating starts on the child's tap, so the child causes the change they are told about. [`applet-play-23`]
69. **After a video, a frame from it sits beside the journey's words.** The snapshot pairs the video's last frame with the journey's term, so the video's word (here "improper fraction") is mapped once and then dropped. [`shape-node-09`, `voice-cpa-02`]
70. **The same choreography resolves the same idea.** A twist or a later case reuses the motion that taught the idea (9.4 reuses 4.2's circle fill), so the child recognises the move. Keep it through rework. [`applet-design-11`]
71. **Judge motion from video, never one still.** A still can catch a transition half way; two first claims on G06C07ST3J1 (overlapping digits, circles "jumping") were frames caught mid-animation.

### From a reviewer's plays (G07P1C08ST5J1 and G05C02ST5J2, November and December 2026)

What the reviewer looked at again and again, over three rounds on two journeys, in pointers sent as annotated screenshots and sketches. Most are directions; cite the nearest rule. Several fixes go against a Content Canvas default: mark those cards Override (section 4).

Openings and recalls

72. **A word problem opens as a scene Max builds while telling it.** The picture of the situation first (the bus on its road, then the view widens to the camp site; the tank filling as the tap runs; the book's edge with a page tag moving down), what to find as a short phrase on top ("Total distance to campsite = ?"), the clue as a fact under the picture. No printed full question, no Step 1-2-3 row, no Given / To find card, no "Read along with me". Then straight to step 1 on the picture. [`voice-cpa-05-nothing-assumes-competence`, `applet-play-20-voice-is-the-question`, `shape-chips-01-chip-or-canvas`]
73. **Every problem in a journey opens the same way.** Once one problem is built as a scene, the next ones follow the same unfolding, so the child spends attention on what is new (here three parts known, not one; a time as the whole). [`applet-design-12-interaction-earns-its-place`]
74. **A recall is generic and quick, in the voice of something known.** No new characters or story; two short instances that change one thing (1/4 of 12, then 1/6 of 12), the second done in one move; "We know that...", "Remember...", never "In maths, 'of' means...". [`shape-arc-07-recall-stays-prior`, `voice-max-03-state-once-then-credit`, `plan-assets-07-recall-the-human-rules`]
75. **A recall is closed with one short line** before the new lesson ("That's what we know. Now, on to something new."), said once. [`shape-node-04-islands-and-bridges`]
76. **A bar-model recall can carry the new model.** Keep it on top and map it onto the new one (each whole onto 0 to 1, each piece onto one division) until the idea is registered. [`shape-arc-06-recall-by-need`, `applet-design-17-model-works-the-maths`]

One model, carried through

77. **The model persists.** The sweet box stays the sweet box across the clue, the trap and the statement: same art, same parts, changed only by moves. Never a grey bar standing in for it. [`shape-arc-09-anchor-specimens`, `applet-play-21-one-board-no-cut`]
78. **Objects, not numerals.** An opened part shows its 12 sweets; tapped parts fill with sweets in the same arrangement. A "12" tile inside a part says the same thing twice and turns the model into labels.
79. **The part's facts sit at the part, the whole's question across the whole.** 1/4 beside the open part, "12 sweets" under it in its brace, "Total = ?" in a brace across all parts. Place tells part from whole. [`applet-design-01-one-claim-one-focal`]
80. **Say a distance travelled as a span,** not with an object that means something else: dashed lines under the road with "120 km" between them, never a milestone (which reads as distance still to go).

The working comes from the model

81. **Sentences are built from the model's own labels.** "1/4 of Total = 12 sweets" is made of copies that travel down from the part label, the total brace and the count; the originals stay. [`applet-play-10-animation-is-maths`; IR12]
82. **A line of working grows from the line above.** Copy the line down and move the term: 1/3 glides across the equals sign and its × turns to ÷. Never pop the new line in finished. Do it the same way in every problem. [IR12, `applet-play-10-animation-is-maths`]
83. **The reciprocal happens to the term itself.** Highlight "÷ 3/8", lift a copy, flip it to 8/3 as its ÷ turns to ×, settle it into the next line. No side window or card showing "3/8 → 8/3". [`applet-play-10-animation-is-maths`]
84. **The answer travels back to the model.** The found value is lifted from the working into the model's question ("Total time to fill = 1 3/7 hours", "Total number of sweets = 12 × 4 = 48 sweets"), not written as a second total elsewhere. [IR23]
85. **A check substitutes and is judged.** The found value moves into the math sentence in place of the unknown, and the sentence takes Content Canvas's correct state when Max says it holds. [Choreography "Check"; Content Canvas 06 States]
86. **Highlights land on the voice cue,** one at a time, gold, released when Max moves on: "of" as Max says "of", the part as he says "one part". [`applet-play-11-voice-is-the-clock`; Choreography "Explain with highlights"]

Layout and Content Canvas as it is

87. **Context on top, working below, question and options in the footer, all on the centre line.** Explanation text and calculations sit on the room, not in a card or container, unless a part of them is highlighted. A working panel that is its own detour may take the light violet surface. [Content Canvas 2.5 zones and skeletons]
88. **Use the components as they are.** Answer options in Content Canvas's own style (no applet override of `.cc-choice`), a judged claim in the standard judged state (border, badge), a time or quantity bar as `fraction · bar` with solid part lines and one fill. Alternating tints suggest the parts differ. [`applet-canvas-03-components-not-markup`]
89. **A vault is a picture with short pills, not paragraphs.** The model, with one phrase per step lighting its part, and the one line to keep. [`applet-trope-02-placement`]

Words, taps and endings

90. **No tap whose answer is already on the board.** After the child has watched ÷ 1/4 flip into × 4/1, "12 ÷ 1/4 is the same as what?" adds a tap and no decision; rewrite the statement with Max's explanation instead. Spark's turn-around is one sentence; the teaching stays with Max. [`applet-design-12-interaction-earns-its-place`, `voice-max-04-the-one-voice`]
91. **Close the story and introduce people before naming them.** The bus drives on and the flags go up when 360 km is found; a hand-off never names someone the child has not met ("Tap to continue", not "to find Aarav's earnings"). [`shape-node-04-islands-and-bridges`, `voice-cpa-05-nothing-assumes-competence`]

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

Every card has: an id that stays stable, the beat (and the time, in a walk), a title that is the fix in one sentence, the screenshot, **Today** (what plays now, with Max's lines quoted from the applet source), **Why it matters**, the **Fix** (move by move, each move tied to the line that starts it), the rule ids in full (`all-core-03`), and the proof.

In a reviewer-led review (section 8) the card also has the reviewer's pointer word for word (`says`), with what each box and arrow on the screenshot asks for, and may have: a second image (`img2`, often the reviewer's sketch), a live model (`embed`, such as a content card), an **Override** note when the fix goes against a rule or a Content Canvas default (name it, and give a way that keeps to it), and the matching general pointer (`pointer`). Ids: H1, H2... for the reviewer's pointers, C1... for Claude's. Fields and an example: `page-template/cards.example.py`.

Keep ids stable once comments exist, because threads anchor to them.

**Severity:** flag, near flag.

**Pass (lens):** child, cadence, config, trope, design, timing.

**Tags**, one or more per card, so every review sorts the same way (the reviewer's three, from 2026-11-25):

| Tag | Key | Covers |
|---|---|---|
| VCC | `vcc` | Visual content communication: how the board shows and moves the idea, in step with the voice. Zones and layout, grouping, highlights, choreography, persistent models, what carries across a segue. |
| Design system | `ds` | Content Canvas components, states, tokens and layout rules: options, judged states, fraction bars, surfaces and cards, colour roles, attention. |
| Story/pedagogy | `story` | What is said and taught, in what order: words, voice, Max and Spark, recalls, questions and taps, flow, hand-offs, story closure. |

Reviews built before 2026-12-08 used visual design (`vcd`), UI (`ui`) and content and story (`content`); the builder reads them as VCC, design system and story/pedagogy.

**Source**, when the review is merged with a human reviewer's play: found by both, reviewer, or Claude. Keep the reviewer's pointer word for word on the card (`says`).

**Status**, one per card:

| Status | Means |
|---|---|
| Breach | Against a rule, with no ruling found in the relay logs |
| Ruled, still bites a child | The owner ruled it, and it still hurts here |
| Config gap | A field exists and is not set |
| Reviewer's direction | Follows the rule today, or no rule reaches it, and the reviewer wants it otherwise. Most of Aswin's calls are now rules; the design and timing items (44 to 62) mostly are not |
| No rule covers it | A real child problem the law does not reach |
| Unproven | Seen once, or the cause is not traced |

**Tag:** journey fix, pattern, law gap. Name patterns shared with another journey as candidates only.

---

## 5. The outputs

**A reviewer-led review** (section 8) has its own page, `page-template/body.reviewer.html`: the build under review, the short version with its themes and counts by tag and source, where to start in fix order with the open questions, the tags, then the cards. The builder also writes the same review as Markdown (`<round>.md`) and an artifact copy (`review.artifact.html`).

**Private artifact page for a walk review, in this order:**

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

**When a human reviewer's play is merged in:** one page, one card per issue, the reviewer's pointer quoted on its card, every pointer checked against the walk where the walk can show it, and a short "how the two reviews saw it" section. Counts by bucket and source go in the short version, so each side's blind spots show.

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

**Video.** `--video` records the whole walk as webm in `<out-dir>/video`. It is the proof for the design pass: blinks, jumps, reveal order and easing do not show in stills.

**Timing.** The walker logs `REPLY <s>s after <act>` at the first new line after each child act, and `SLOW` past `--slow` seconds (default 2). `python3 timing.py <walk-folder>` turns a walk log into three tables: act to reply, vaults and snapshots the journey left without a tap, and seconds and acts per applet. On G06C07ST3J1 the median reply was 4 seconds, up to 7 inside applets and 13 after a chip; 4.4 answered in 1 to 2, so it can be done.

**Leave the planned roads.** The wrong map misses each gate the same way. Also try, with `cmd.txt` or the wrong map:
- over-fill or over-shade wherever the child builds a count, then press Check;
- a wrong tap on every choice, watching where the wrong option travels;
- a right answer built in an unusual way (the last quarter shaded somewhere else), watching whether the board keeps it.

**Answers through `auto()`.** journey-kit minis give each step's right move through `auto()`, not `expected()`. The walker reads both; without it every gate waits out the hand-off and the main walk becomes an idle walk.

**Proof.**

- `net.log` holds every TTS text and audio size. It is the authority on what was spoken, because the walk log can miss a repeated line.
- Use a real mouse probe where a tap target matters (`tap x y` in the walk's cmd.txt clicks the page at those coordinates).
- That probe also logs session traffic, and the log holds an access token and the test student's email. Redact them straight away.

**Child packet.** `child_packet.py` in this kit makes contact sheets of 6 frames with a timeline. Use it. Kapil's run sent 178 single frames, and the subagent saw only 74 after an image limit and took 47 minutes. Rename frames so step ids do not leak.

**Checks.** Compare applet dialogues with the journey's snapshot only if it helps a person. Count words over 16, praise words, notation, and how often the key idea is said.

**Comments.** Read them with `ArtifactComments`. Threads not sent to Claude cannot be replied to or resolved, so say which stay open.

---

## 7. Reviewers' comments, in their words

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

### A human reviewer's play of G06C07ST3J1 (review document, 2026-11-24)

33 pointers with 19 screenshots, folded into section 3 as items 44 to 62. A few in the reviewer's words:

| Where | Pointer |
|---|---|
| Every board | "The layout needs a simple broad structure for what kind of visual element appears where." Header for titles, context and intent; main area for the key visual; footer for conversational and instructional text |
| 2.1 dot | "Keep its opacity solid throughout, Only grow and shrink it slightly harmonically" |
| 2.1 after 7/4 | "Identify how many beats of info happens in dialogue and highlight the visuals accordingly for it" |
| 2.1 read | "When tapped on wrong, Let only the buttons become red and they need not move to the position" |
| 2.1 sort | "the whole drag and drop setup can appear together at once instead of sequential reveal"; "it needs to have card in three states" |
| 2.1 bins | "Keep the containers fixed sizes throughout" |
| Snapshot to 4.1 | "Separate out only 9/4 and retain it at the center as a part of a question text as max asks questions. When spark enters ... Let the 9/4 fraction move up" |
| Spark | "Spark stays through out the context until there is a resolution to misconception" |
| After an act | "Dialogue after a user action currently takes a long delay, It needs to be quicker" |
| 4.4 | "When i shade the quarters like this below, it needs to give a feedback about wrong count of shades" |
| Vault | "Math vault to next node should not be automatic" |
| 9.4 | "It is not a fill in the blank question, it is a yes or no question" |

### The notes passed between the sessions

The 31 notes from the first review are in `review/G05C02ST4J1_v66/page/comments-extract-for-other-reviews.md`, with the traced field names. Section 3 folds them in.

### A reviewer's plays (December 2026)

46 pointers over three rounds (G07P1C08ST5J1 twice, G05C02ST5J2), sent as annotated screenshots and sketches, folded into section 3 as items 72 to 91. A few in the reviewer's words:

| Where | Pointer |
|---|---|
| G07P1C08ST5J1 1.3 | "Recall segment it can be generalised, It need not be specific to nisha's case." "The tone of the narration can be like 'we know that' as it is recall" |
| G07P1C08ST5J1 1.6 | "Form this sentence by bringing together copies from the labels of the main sweet box visualisation" |
| G07P1C08ST5J1 1.6 | "this is explanation text, need not be inside a card/container unless specific parts within it are highlighted" |
| G07P1C08ST5J1 1.7 | "To show reciprocal do these in steps: 1. First highlight and make a copy of 1/4 with division symbol before it, 2. Flip it and change the sign to multiplication" |
| G07P1C08ST5J1 2.1 | "Dont use milestone visual here, as it usually communicates distance to the destination and not distance travelled" |
| G07P1C08ST5J1 3.1 | "Follow the same unfolding of the visual and solution as the previous question here" |
| G07P1C08ST5J1 3.2 | "form the division in the time bar along with the division in the tank, use solid borders like the standard fraction bar model" |
| G05C02ST5J2 2.4 | "Using this (the recall bar model) as the upper context, visualise the fraction on number line" |

### The original ask

> walk this as a child who is getting into grade 5, both the speech flow and the corresponding visual flow. pay attention to whether anything is confusing / ambiguous, anything comes up that seems out of place, anything is a tad too redundant or, on the flip-side, a tad too tedious, anything that does not connect in a congruent learning flow, anything that could have ended as "sweet or oops" which is speaking too much right now. then run another pass with cadence to relay rules primarily around teaching flow and arc and max/spark voice, and pacing - where things need more time to register and where things are too slow for this age. then run another pass at the config code. record every finding that is a flag or almost flag as a visual screenshot with remarks, say in an html file or a doc. remarks - why things seem wrong and what a potential fix is.

---

## 8. Reviewer-led review

The reviewer plays the build and sends pointers one at a time; Claude turns each into a card as it arrives, checks it against the journey and the law, and republishes the page. Claude does not walk the journey unless asked. This is how G07P1C08ST5J1 and G05C02ST5J2 were reviewed in November and December 2026.

**Set up the round.**
- Confirm the build being played: the live journey, or a throwaway ("dev version"). Search the CMS by title if a throwaway is named (`cms_get /v1/journey-composer?q=<key>`), and pull exactly that graph and its applets. Re-pull when its graph is saved again during the review, keep the earlier pull beside it, and say what changed.
- One folder per round: `<journey>/review-notes/review-<date>/` with `cards/` (screenshots and sketches), `page/` (`cards.py`, `body.html` from `body.reviewer.html`, the builder's outputs) and `<round>.md`. A new round on a new build starts a new folder and a new page; never carry, merge or report on an earlier round's cards.
- Publish the empty page at once, so the reviewer has the link.

**For each pointer.**
- Read every annotation, not only the text: a box marks the element meant, an arrow from an element to a place means move it there, a cross means remove, a box beside one row means one per row. List them before writing the card, and re-check the screenshot against the card after.
- One card per issue. A screenshot with three asks makes three cards; one ask across several screens makes one card. When the reviewer says "adding to the previous pointer", amend that card (its `says`, fix and images), do not add one.
- Find what plays today in the applet source and the graph of the build under review, and quote it. Where the applet restyles a component or breaks a rule, name the file and line.
- Tag it (VCC, design system, story/pedagogy), set severity and status, and cite rules read fresh this session. If the fix goes against a rule or Content Canvas default, mark it Override.
- When a later pointer contradicts an earlier card, follow the later one and say so on the card. When a number in a pointer looks like a slip (1/3 for 1/6), write the card with the likely number and ask.
- Rebuild (`python3 build.py <round> "<title>"`) and republish to the same link. Reply with what the card says in a few lines.

**When the reviewer says the review is complete.**
- Write SHORT, THEMES, START and OPEN_QUESTIONS in `cards.py`, rebuild, republish. Give the Markdown file on request.
- Sharing the page is the reviewer's, from its Share menu. The relay is updated only on the reviewer's go, in this order of preference: the Classroots Work dashboard's "Ask for changes" with a short summary and the link (drafted for the reviewer to paste); a `publish_status` note only when the dashboard cannot be used; a `team_note` on the chapter when the journey is already closed and the pointers are follow-ups. Hyphens only in anything relay-bound.
- Add what recurs to the general pointers library, and to section 3 here.
