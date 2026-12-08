# Example cards, from the G04C05ST1J3 review. One card per finding; ids stay stable once comments exist.
# Fields: id, sev (flag | near), beat, t, img (path from the review folder) or code (text instead of a picture),
# lens (child | cadence | config | trope | design | timing), status (breach | ruled | config | direction | norule | unproven),
# tag (journey | pattern | law), title, hears, why, fix, rules (full ids, checked against the law), prov (the proof).
# Optional: buckets (one or more of vcc | ds | story), src (both | human | claude), says (a human reviewer's pointer, verbatim),
# img2, embed, overrides, pointer. See page-template/cards.example.py for the reviewer-led card.
C = [{'id': 'J1',
  'sev': 'flag',
  'beat': '5.1 to 5.3',
  't': '10:04 to 10:42',
  'img': 'cards/J1.jpg',
  'lens': 'cadence',
  'status': 'ruled',
  'tag': 'journey',
  'title': 'Spark claims two quarters right after Max has said the rule',
  'hears': 'The number at the bottom decides the number of parts that make a whole. Five one-fifths make a whole. Six one-sixths make a '
           'whole. ... Let us try quarters next. How many quarters will fill the whole? (Spark) Easy! Two quarters make a whole!',
  'why': 'Thirty seconds before Spark speaks, 5.1 closes on the rule itself, with "5 one-fifths" and "6 one-sixths" on the board, and 5.2 '
         'then shows a whole beside a piece marked 1/4. Spark\'s claim is the KG\'s own confusion (791.2: "2 quarters, taking a quarter '
         'for the bigger piece"), which is good, but by now the answer is on screen and in Max\'s words. The child is not tempted; they '
         'only repeat what Max said. The trap sits after its evidence, so the "Is Spark right?" chip tests memory, not thinking.',
  'fix': 'Open step 2 with Spark: after 4.1, Max: "How many quarters fill the whole?" Spark: "Easy! Two quarters!" Max: "Is Spark right?" '
         '(chips), then the child fills the quarters (5.4). Then the sixths fill from 5.1, and the rule "the number below the line says '
         'how many make the whole" lands once, in the snapshot. Drop 5.2. The fifths demo at 5.1 can go, because 7.1 fills fifths again.',
  'rules': 'voice-spark-01-the-peer; voice-spark-08-bait-before-the-do; voice-cpa-09-reveals-unspoiled',
  'prov': 'Main walk frames 0622s and 0637s; spoken lines in the TTS log at 603 to 637s. Spine ruling 1 (feedback 2254, 2283) kept the '
          'order on 2026-11-02, when the clip at 2.2 was the evidence. In v27, 5.1 now sits straight before the trap and says the rule in '
          'words.'},
 {'id': 'J13',
  'sev': 'near',
  'beat': '1.2, 4.1, 6.2',
  't': '0:26, 8:36, 12:21',
  'code': 'Next button pixel at (1042,722), main and end walks\n'
          '1.2  0:17-0:26  (233,236,239) grey while "Tap the blue arrow to learn the first objective."\n'
          '     0:31        (28,126,214)  blue\n'
          '4.1  8:30-8:36  (233,236,239) grey while "Tap the blue arrow to learn how many pieces make a whole."\n'
          '6.2  12:19-12:24 (233,236,239) grey while "... Tap the blue arrow to learn how a fraction has its name."\n'
          'live graph: advanceOn "tap", advanceAfterSeconds 1 on all three',
  'lens': 'config',
  'status': 'config',
  'tag': 'pattern',
  'title': '"Tap the blue arrow" while the arrow is grey',
  'hears': 'Tap the blue arrow to learn the first objective.',
  'why': 'On all three tap beats the arrow is grey through the line that names it, and turns blue seconds later. A child who taps on the '
         'word "tap" gets nothing.',
  'fix': 'advanceAfterSeconds 0 on 1.2, 4.1 and 6.2. One field each.',
  'rules': 'applet-pace-03-advance-after-one-second; applet-play-03-voice-ends-the-beat',
  'prov': 'Pixel reads of frames 0017s to 0031s, 0510s to 0521s (main) and 0095s to 0111s (end walk).'}]
