Review this published journey as a child would meet it.

Share link: [share link]
Grade: [the journey's own grade]

Ground rules
- Prove, do not assume. Every claim cites a relay read, a frame, or a line from the TTS log.
- Nothing goes to the CMS, the relay or seat_feedback. Copy law: hyphens only, never em or en dashes.
- Raise only what a seat and a human can fix. Engineering items get one line.

1. Re-seat. Read RULES-AND-GUIDELINES, BUILD-GUIDE, RELAY-SEAT-GUIDE and SEAT-FIRST-PROMPT fresh with get_doc (follow next_offset, write to a file). Note the rules dated after the journey's approvals. Check tool_versions.

2. Facts. From the live graph, establish the key, the version and the owner. Read journey_status and feedback_list for the owner's rulings. Read the KG objective (checkpoints, common mistakes, words needed), the book pages, the video transcript, every applet zip (dialogues, policy, steps) and each trope's brandedLine.

3. Walk it on the share link, muted, with frames every few seconds:
   - a main walk at child pace;
   - a wrong walk: miss every gate three times, pick the wrong Spark chip, hold one gate untouched for 170 seconds;
   - probes off the planned roads: over-fill wherever a count is built, a wrong tap on every choice, a right answer built an unusual way.
   Run the main walk with --video. The TTS log is the record of what was spoken.

4. Child pass. Give a fresh subagent only contact sheets and a neutral timeline (no rules, no config). It reads as a child of that grade and flags anything confusing, out of place, redundant, tedious or not connected, any word used before it is taught, and any reply that could have been "sweet" or "oops".

5. Cadence pass. Who acts when, and when the first real choice comes. Where things need more time, and where they are too slow. Max and Spark voice against the law. Propose a reduced flow that keeps every checkpoint, with the seconds it saves.

6. Trope pass. For each trope: placement, the branded line as written, the setup line around it, and a keep-in-mind line after each snapshot and vault.

7. Config pass. Trace each finding to a field before calling it platform. Check first:
   - advanceAfterSeconds 0 on tap beats;
   - quizSpeakQuestion, and wrongAnswerResponse on every quiz item;
   - objectivesTitle, with recap rows that say "we explored";
   - whether the wrong-answer rungs actually play;
   - the idle ladder;
   - whether Spark stays to own the resolution.

8. Design pass, from the video and the frames. For each board:
   - where things sit: header (question, conclusion), main area (the key visual), footer (instructions);
   - card and slot states: elevated to move, flat once placed, slot the shape and size of its card;
   - containers that hold their size, and a setup that is complete before the voice;
   - attention by a size pulse, never a blink or a red ring;
   - what carries across each segue, and whether each character stays until their idea is settled;
   - where a wrong pick goes, and whether the child's own marks survive Check.

9. Timing pass. Run timing.py on the main walk: act to reply (flag over 2 seconds), vaults and snapshots left without a tap, seconds and acts per applet.

10. Filter every finding:
   - Lock one word from the book, then the KG.
   - The visual carries the idea: no saying it again.
   - Replies are a word or two (nice, good, sweet); a wrong reply reads like "Not yet. Look at the bottom number."
   - No achievement lines, no question without an answer taken, and stop after the last act.
   - The trap comes before its evidence, and Spark owns the resolution.
   - Don't flag video length alone, and don't over-read.
   - Check every card against its frame, and every rule id against the law.
   - Give every card one or more tags: VCC, design system, or story/pedagogy.

Output
- One private artifact page. Its sections:
  - short version
  - where to start
  - who acts when
  - pacing
  - sweet or oops
  - wrong answers
  - tropes
  - words before they are taught
  - reduced flow
  - cards, with working filters: each card has a screenshot, what is heard, why it seems wrong, a possible fix, rule ids, proof, a flag or near flag, a status and its tags
  - what worked
  - what this could not see
- One standalone file for the owner with no review notes.
- If a human reviewer's play is given to you, merge it: one card per issue, their pointer quoted on its card, the source (both, reviewer, Claude) on each card, and a section on how the two reviews saw it.
- Done is the link, the file, and the top findings. Then read my comments on the page, never resolve them, and apply them.
- If I would rather play it myself and send pointers, use SEAT-PROMPT-REVIEWER-LED.md instead.
