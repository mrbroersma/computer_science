# Grade 8 · Unit 1 · Lesson 3: Two Conditions at Once. Build: python3 -I g8-u1-l3.py
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from guide import Guide, SHARE, SCREENSHOT, PASTE, cap

g = Guide('Two Conditions at Once', 8, 1, 'Code Studio', 3,
          'How can a program check more than one thing before it acts?', 'blue', ai=True)

g.callout('HOW THIS WORKS', [
    'You and your partner work through this guide in order. Keep the <b>Lesson 3</b> page of cs.dmcsemail.org open in another tab. It has the links you need, and it tells you when to check your answers.',
    'Partner A reads each step out loud. Switch readers at the start of each Part. Your pair shares one micro:bit and a USB cable. You each build your own program on your own Chromebook and test it in the simulator, then take turns downloading it to your micro:bit. You each type your own answers in your own copy of this guide.',
    'Your teacher can see this guide while you work. It saves by itself, so there is nothing to turn in.',
    'Stuck? 1) Reread the step. 2) Ask your partner. 3) Ask the <b>Code Coach</b> Gem for a hint (link on the Lesson 3 page). 4) Raise your hand.'])

g.callout('📌 QUICK REVIEW — study this page for the quiz',
          big='The loop visits every LED. The condition decides which ones light.',
          lines=['What to know:'], bullets=[
    'A <b>condition</b> is a question that is either true or false, like <b>x = 0</b>.',
    'A <b>compound condition</b> joins conditions. <b>and</b> is true only when both parts are true. <b>or</b> is true when at least one part is true. <b>not</b> flips true and false.',
    'An <b>if</b> block inside a nested loop checks every LED and plots only the ones where the condition is true.',
    'Test a condition with points that <b>should</b> light and points that <b>shouldn’t</b>.'])

g.key_words([
    ('condition', 'A question that is true or false.', 'x = 0'),
    ('compound condition', 'Two or more conditions joined with and, or, or not.', 'x = 0 or y = 0'),
    ('and', 'True only when both conditions are true.', 'x = 0 and y = 0 is true only at (0, 0)'),
    ('or', 'True when at least one condition is true.', 'x = 0 or y = 0 is true on the whole left column and top row'),
    ('not', 'Flips a condition: true becomes false, false becomes true.', 'not (x = 2) is true everywhere except column 2'),
])

g.banner('Warm-up — School Rules')
g.question('“You can go to recess if you finished your work AND it isn’t raining.” Write a different school rule that uses AND or OR.',
           'A rule that uses … is…')

g.banner('Read This First — and, or, not')
g.p('In Lesson 2, your nested loop visited all 25 LEDs and plotted every one. Now put an <b>if</b> block around the plot. The loop still visits every LED, but it only plots when the condition is true.')
g.table(['Condition', 'True when…', 'What it draws'], [
    ['x = 0', 'x is 0', 'The left column'],
    ['x = 0 <b>or</b> y = 0', 'x is 0, or y is 0, or both', 'The left column and the top row'],
    ['x = 0 <b>and</b> y = 0', 'x is 0 and y is 0 at the same time', 'Only the top-left LED'],
    ['<b>not</b> (x = 0)', 'x is anything but 0', 'Every column except the left one'],
], widths=[30, 35, 35])
g.p('In MakeCode, these blocks are in <b>Logic</b>: the <b>if</b> block, the comparison block <b>0 = 0</b>, and the <b>and</b>, <b>or</b> and <b>not</b> blocks.')
g.callout('THE BIG IDEA', big='The loop visits every LED. The condition decides which ones light.')

g.banner('Part 1 — Predict')
g.number('For each point, would the condition be true? Write T or F.')
q2 = g.q
g.table(['Point (x, y)', 'x = 0 or y = 0', 'x = 0 and y = 0', 'x = y', 'not (y = 4)'],
        [[p, '', '', '', ''] for p in ['(0, 3)', '(2, 2)', '(0, 0)', '(4, 4)', '(3, 1)']], widths=[20, 20, 20, 20, 20])
g.callout('LOCK IN, THEN CHECK', [
    f'Agree with your partner on every answer, then open the Lesson 3 page and click <b>Check: True or False</b>. Don’t change your answers. If you missed one, figure out why before you move on.'])

g.banner('Part 2 — Draw a Border')
g.steps([
    'Go to <b>makecode.microbit.org</b> (check that you’re signed in with Clever, top right) and start a <b>New Project</b> named <b>L3 Conditions</b>. Rebuild your nested loop from Lesson 2 with the variables x and y (open your L2 Loops project in another tab if you need to look at it).',
    'From <b>Logic</b>, drag an <b>if true then</b> block into the inner loop and move the <b>plot x y</b> block inside it.',
    'Build the condition for a border, the outside ring of LEDs: x is 0 <b>or</b> x is 4 <b>or</b> y is 0 <b>or</b> y is 4. To join four parts, put <b>or</b> blocks inside each other.',
    'Run it in the simulator, then download it to your micro:bit. Check that the 16 outside LEDs light and the 9 inside ones don’t.'])
g.number('Test your border.')
g.table(['Test point', 'Should it light?', 'Did it light on the micro:bit?'], [
    ['(0, 2)', 'Yes', ''], ['(4, 4)', 'Yes', ''], ['(2, 2)', 'No', ''], ['(1, 3)', 'No', ''],
], widths=[30, 35, 35])

g.banner('Part 3 — Diagonal and Checkerboard')
g.steps([
    'Change the condition so the program draws a <b>diagonal</b> line from the top-left to the bottom-right. (Look at your Part 1 answers. Which condition was true at (0, 0), (2, 2) and (4, 4)?)',
    'Now draw a <b>checkerboard</b>: every other LED lit, like a chess board. Hint: on a checkerboard, x + y is even on the lit squares. In <b>Math</b>, the <b>remainder of … ÷ 2</b> block tells you whether a number is even: the remainder is 0.',
    'Download each pattern to your micro:bit and check your test points on the real LEDs.',
    f'Share your checkerboard: {SHARE}. Then {SCREENSHOT}. Paste the link and the screenshot in the rows under Question 4 ({PASTE}).'])
g.p('Stuck on the checkerboard? The <b>Code Coach</b> Gem is a version of Gemini your teacher set up for this unit. It gives hints and asks questions, but it won’t write your code for you. Open it from the link on the lesson page. Ask it for a hint, not the answer, for example: <i>I’m drawing a checkerboard on a micro:bit with a nested loop. My condition is … and it lights every LED. What should I think about?</i>')
g.number('My patterns.', tag='help')
q4 = g.q
g.table(['Pattern', 'My condition', 'A point that should light', 'A point that shouldn’t'], [
    ['Diagonal', '', '', ''], ['Checkerboard', '', '', ''],
], widths=[18, 34, 24, 24])
g.table(None, [
    ['<b>Checkerboard share link</b>', ''],
    ['<b>Screenshot of my checkerboard blocks</b>', ''],
], widths=[35, 65])
g.callout('✅ CHECK YOUR ANSWERS', [
    f'When Question {q4 + 0} is done, open the Lesson 3 page and click <b>Check: Pattern Conditions</b>. Your blocks can look different and still be right. Check them with your test points.'])
g.callout('DID YOU KNOW?', [
    'Search engines use and, or and not too. Searching <b>micro:bit projects -music</b> means “micro:bit and projects, but not music.” Programmers call these Boolean conditions, after George Boole, who worked out the math of true and false in the 1850s.'])

g.question('Did you ask the Code Coach Gem for help? If yes, what did you ask, and how did its hint change your condition? If not, what would you ask it about the X in Done Early?',
           'I asked… Its hint… so I changed…', tag='gem')

g.banner('Wrap Up')
g.question('Why is it important to test your condition with a point that should NOT light, not just points that should? Use your border or checkerboard as an example.',
           'If I only tested points that should light… For example…', lines=3)

g.callout('BEFORE YOU FINISH', checklist=[
    'Warm-up: Question 1 has a rule with AND or OR.',
    'Part 1: Question 2 has T or F for every box, checked.',
    'Part 2: Question 3 has all four test results for your border.',
    'Part 3: Question 4 has both conditions, test points, your share link and a screenshot, and you opened the check. Question 5 says how you used the Gem.',
    'Wrap Up: Question 6 uses an example from your program.'])

g.callout('DONE EARLY?', [
    'Draw a big <b>X</b> across the screen. You need two diagonals joined with <b>or</b>. (Hint: on the second diagonal, x + y = 4.) Then use <b>not</b> to draw everything <i>except</i> the X.'])
g.response('My X condition… My “not X” condition… Share link…')

g.build('g8-u1-l3')
