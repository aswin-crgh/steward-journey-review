# Review cards for one review round of one journey (REVIEW-STANDARD.md, sections 4 and 8). Copy to <round>/page/cards.py.
# One card per issue, appended as the reviewer sends pointers; the page and the .md are rebuilt after each one.
# Ids: H1, H2... for the reviewer's pointers, C1... for anything Claude adds. Ids stay stable once the page is shared.
#
# Fields
#   id, src (human | claude | both), sev (flag | near), beat ("1.5", "1.3 to 1.4"), status
#   buckets  one or more of
#            vcc    visual content communication: how the board shows and moves the idea, in step with the voice
#                   (zones, grouping, highlights, choreography, what carries across a segue, persistent models)
#            ds     design system: Content Canvas components, states, tokens and layout rules
#                   (options, judged states, fraction bars, surfaces and cards, colour roles, attention)
#            story  story/pedagogy: what is said and taught, in what order
#                   (words, voice, Max and Spark, recalls, questions and taps, flow, hand-offs, story closure)
#   status   breach (against a rule, no ruling found) | ruled (the owner ruled it, it still bites) | config (a field exists,
#            unset) | direction (the reviewer wants it otherwise; no rule, or the rule allows today's) | norule | unproven
#   title    the fix, as one sentence the creator can act on
#   says     the reviewer's pointer as written. For an annotated screenshot, add in brackets what each box and arrow asks
#            for ("(Annotated: move 12 sweets above, into the part's brace.)"). A later "adding to the previous pointer"
#            is appended here, not made a new card.
#   hears    Today: what plays now, from the applet source and the graph of the build under review, with the lines quoted
#   why      why it matters for the child; plain words, no rule talk
#   fix      what to build, move by move, each move tied to the line of Max's that starts it
#   rules    full rule ids and Content Canvas sections, read fresh from the relay this session
#   prov     where the facts came from: the build (throwaway or live id), applet and line, the reviewer's screenshot
#   optional img (the reviewer's screenshot, path under the round folder), img2 (a second screen or the reviewer's sketch),
#            code (text in place of a picture), embed [(path under page/, caption)] (a live model, e.g. a content card),
#            overrides (the rule or Content Canvas default this fix goes against, and a way that keeps to it),
#            pointer (the matching general pointer in reviews/pointers, e.g. P02)
C = [
{'id': 'H1', 'src': 'human', 'buckets': ['vcc', 'story'], 'sev': 'flag', 'beat': '1.3', 'status': 'direction', 'img': 'cards/s01.png', 'pointer': 'P02',
 'title': 'Make the recall generic: two quick narrated rows, 1/4 of 12 then 1/6 of 12, each ending in "of means times"',
 'says': 'Recall segment can be generalised, it need not be specific to Nisha\'s case. Present it as a generic Max-narrated sequence of animations ... The tone of the narration can be "we know that", as it is a recall, instead of sounding like a fresh concept.',
 'hears': 'Today: "Diya\'s family has a box of 12 sweets for Diwali. Diya gives one-fourth of the box to her friend Nisha. How many sweets does Nisha get?" ... "So Nisha gets 3 sweets." One case, told as a story.',
 'why': 'A recall only has to bring back the prior skill on its simplest instances. Two rows that change one thing let the child see the rule hold; told as a story with new characters, it reads as a new lesson before the new lesson.',
 'fix': 'One board, two rows, each line starting its move, voiced as known ("We know that..."): row 1 brings in 12 sweets, deals them into 4 parts, writes 1/4 x 12 = 3 with "of" lit gold as it is said; row 2 fills 6 parts in one move, writes 1/6 x 12 = 2, and one part is matched to the answer.',
 'rules': 'shape-arc-07-recall-stays-prior; voice-max-03-state-once-then-credit; applet-play-11-voice-is-the-clock; Content Canvas 2.5 platform-hues (gold highlight)',
 'prov': 'Throwaway 3f7bd004 as pulled 3 Dec; applet 1.3 r26 dialogues.default.js; reviewer\'s screenshot.'},
]

# Written once the reviewer says the review is complete (empty until then).
SHORT = ''
THEMES = []          # [(bold lead, sentence citing card ids)]
START = []           # [(bold lead, sentence citing card ids)], in fix order
OPEN_QUESTIONS = ''  # points the reviewer still has to rule on
ORDER = ['1.1', '1.2', '1.3', '1.4', '1.5', '2.1', 'header', 'every', 'whole']  # the beats in delivery order, for sorting
