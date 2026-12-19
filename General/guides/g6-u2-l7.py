# Grade 6 · Unit 2 · Lesson 7: Trace and Debug. Build: python3 -I g6-u2-l7.py
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from guide import Guide

g = Guide('Trace and Debug', 6, 2, 'Algorithms and Flowcharts', 7,
          'How do you find the mistake in someone else’s algorithm?', 'green')

g.callout('HOW THIS WORKS', [
    'You and your partner work through this guide in order. Keep the <b>Lesson 7</b> page of bro.dmcsemail.org open in another tab. It tells you when to check your answers.',
    'Partner A reads each step out loud. Switch readers at the start of each Part. Each of you types your own answers in your own copy of this guide.',
    'Your teacher can see this guide while you work. It saves by itself, so there is nothing to turn in.',
    'Stuck? 1) Reread the step. 2) Ask your partner. 3) Check the Lesson 7 page. 4) Raise your hand.'])

g.callout('📌 QUICK REVIEW — study this page for the quiz',
          big='Trace it exactly, compare what you expected with what happened, then fix and test again.',
          lines=['What to know:'], bullets=[
    'To find a bug, <b>trace</b> the flowchart with a test case and follow every arrow exactly as drawn.',
    'Compare the <b>expected result</b> (what should happen) with the <b>actual result</b> (what really happens). If they don’t match, you found a bug.',
    'Three common flowchart bugs: a <b>dead end</b> (a path that never reaches an ending), an <b>unlabeled branch</b> (you can’t tell which arrow is Yes), and an <b>infinite loop</b> (a path that repeats forever because nothing changes).',
    'After you fix a bug, run the same test case again to be sure it works.'])

g.key_words([
    ('dead end', 'A path that stops before it reaches an ending.', '“Go to C,” but there is no C'),
    ('infinite loop', 'A loop that never stops, because nothing changes each time around.', 'Asking “Is it full?” over and over without adding water'),
    ('expected result', 'What should happen when you run a test case.', 'Expected: Buy hot lunch'),
    ('actual result', 'What really happens when you follow the algorithm exactly.', 'Actual: Stuck at C'),
])

g.banner('Warm-up — Directions That Didn’t Work')
g.question('Think of a time you followed directions (a recipe, a game, a map) and it didn’t work out. What went wrong in the directions?',
           'I was trying to… The directions… What went wrong was…')

g.banner('Read This First — Three Kinds of Bugs')
g.p('A computer follows a flowchart <b>exactly</b>. It can’t guess what you meant. When something goes wrong, a programmer <b>traces</b> the flowchart with a test case, one arrow at a time, and writes down two things:')
g.table(['Expected result', 'Actual result'], [
    ['What <b>should</b> happen for this test case.', 'What <b>really</b> happens when you follow every arrow exactly as drawn.'],
], widths=[50, 50])
g.p('If they don’t match, there’s a bug. Here are the three bugs you will hunt today:')
g.table(['Bug', 'What it looks like', 'How to fix it'], [
    ['<b>Dead end</b>', 'An arrow points to a step that isn’t there, or a path just stops with no ending oval.', 'Add the missing step or ending.'],
    ['<b>Unlabeled branch</b>', 'Two arrows leave a diamond, but they don’t say Yes and No, so you can’t tell which one to follow.', 'Label each arrow Yes or No.'],
    ['<b>Infinite loop</b>', 'An arrow goes back to an earlier question, but nothing changes in between, so the answer is the same forever.', 'Add a step inside the loop that changes something.'],
], widths=[20, 50, 30])
g.callout('THE BIG IDEA', big='Expected vs. actual: when they don’t match, trace back to find the bug.')

g.banner('Part 1 — Bug Hunt')
g.p('Each flowchart below has <b>one</b> bug. Trace each one with its test case. Follow the arrows exactly, even when it seems silly.')
g.p('<b>Flowchart 1: Lunch</b>')
g.table(['Decision', 'If Yes', 'If No'], [
    ['<b>A.</b> Did you bring a lunch?', 'End 1: Go to your table', 'Go to B'],
    ['<b>B.</b> Do you have lunch money?', 'End 2: Buy hot lunch', 'Go to C'],
], widths=[40, 30, 30])
g.p('<b>Flowchart 2: Recess</b>')
g.table(['Decision', 'Arrow 1', 'Arrow 2'], [
    ['<b>A.</b> Is it below 20°F outside?', '→ End 1: Indoor recess', '→ End 2: Outdoor recess'],
], widths=[40, 30, 30])
g.p('<b>Flowchart 3: Fill a water bottle</b>')
g.table(['Step or decision', 'If Yes', 'If No'], [
    ['<b>Start.</b> Hold the bottle under the fountain.', '', ''],
    ['<b>A.</b> Is the bottle full?', 'End: Put the cap on', 'Go back to A'],
], widths=[40, 30, 30])
g.number('Trace each flowchart with its test case. Write the expected result, the actual result, and the kind of bug.')
q2 = g.q
g.table(['Flowchart and test case', 'Expected result', 'Actual result (follow it exactly)', 'Kind of bug'], [
    ['<b>1.</b> No lunch and no money', '', '', ''],
    ['<b>2.</b> It’s 10°F outside', '', '', ''],
    ['<b>3.</b> The bottle is empty', '', '', ''],
], widths=[28, 22, 30, 20])
g.question('Write a fix for each flowchart. Say exactly what you would add or change.',
           '1) I would add… 2) I would label… 3) I would add a step…', lines=3)
g.callout('LOCK IN, THEN CHECK', [
    f'Agree with your partner on Questions {q2} and {g.q} before you check. Then open the Lesson 7 page and click <b>Check: Bug Hunt</b>. Don’t erase your answers. If you missed a bug, add a sentence to Question {g.q}.'])

g.banner('Part 2 — Plant a Bug')
g.p('Now you make a buggy flowchart for your partner to fix. Start with the flowchart you drew in Lesson 6.')
g.steps([
    'Open your <b>Lesson 6</b> guide in a new tab. Click your flowchart once and press <b>Ctrl + C</b>.',
    'Come back to this guide. Click in the green box under Question 4 and press <b>Ctrl + V</b>.',
    'Click the pasted flowchart, then click <b>Edit</b>. Plant <b>one</b> bug: delete an ending oval (dead end), delete a Yes or No label (unlabeled branch), or point a No arrow back to the same diamond (infinite loop).',
    'Click <b>Save and close</b>. Don’t tell your partner which bug you planted.',
])
g.question('My flowchart with one planted bug.', 'Paste and edit your flowchart in this box.', lines=6)
g.question('Which bug did you plant, and where? Don’t let your partner read this yet.',
           'I planted a … at …')

g.banner('Part 3 — Debug Your Partner’s Flowchart')
g.steps([
    'Turn your Chromebook so your partner can see your Question 4, and look at theirs. Keep typing in your own guide.',
    'Make up a test case for each ending. Trace each one exactly as drawn. Write your results in the table in <b>your own</b> guide.',
    'When expected and actual don’t match, you found the bug. Tell your partner what it is and how to fix it.',
    'Now fix the bug in your own flowchart (click it, then <b>Edit</b>). Run the test case that failed again.',
], start=5)
g.number('My test cases for my partner’s flowchart.')
q6 = g.q
g.table(['Test case', 'Expected result', 'Actual result', 'Match?'], [
    ['', '', '', ''], ['', '', '', ''], ['', '', '', ''],
], widths=[34, 24, 26, 16])
g.question('What bug did you find in your partner’s flowchart? Did they plant it, or was it a bug they didn’t mean to make?',
           'The bug I found was… It was planted / not planted…')
g.callout('✅ CHECK YOUR ANSWER', [
    f'When Question {g.q} is done, open the Lesson 7 page and click <b>Check: Debugging Steps</b>. Make sure your partner fixed their flowchart and retested it.'])

g.banner('Wrap Up')
g.question('Why do programmers compare the expected result with the actual result? Use one of today’s bugs in your answer.',
           'Comparing expected and actual helps because… For example, in Flowchart … the expected result was … but the actual result was …', lines=3)

g.callout('BEFORE YOU FINISH', checklist=[
    'Warm-up: Question 1 is answered.',
    'Part 1: Question 2 has expected, actual and the kind of bug for all three flowcharts. Question 3 has a fix for each, and you opened the check.',
    'Part 2: Question 4 has your flowchart with one planted bug. Question 5 says what you planted.',
    'Part 3: Question 6 has at least three test cases for your partner’s flowchart. Question 7 is answered, and your own flowchart is fixed.',
    'Wrap Up: Question 8 uses expected and actual.'])

g.callout('DONE EARLY?', [
    'Some loops are fine: “Is the bus here? No → Wait one minute → back to the question” stops, because time passes. Write your own loop that <b>does</b> stop, and say what changes each time around.'])
g.response('My loop: … What changes each time: …')

g.build('g6-u2-l7')
