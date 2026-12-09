# Grade 8 · Unit 1 · Lesson 2: Loops Inside Loops. Build: python3 -I g8-u1-l2.py
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from guide import Guide, SHARE, SCREENSHOT, PASTE, cap

g = Guide('Loops Inside Loops', 8, 1, 'Code Studio', 2,
          'How can two loops work together to cover a whole grid?', 'blue', ai=True)

g.callout('HOW THIS WORKS', [
    'You and your partner work through this guide in order. Keep the <b>Lesson 2</b> page of cs.dmcsemail.org open in another tab. It has the links you need, and it tells you when to check your answers.',
    'Partner A reads each step out loud. Switch readers at the start of each Part. Your pair shares one micro:bit and a USB cable. You each build your own program on your own Chromebook and test it in the simulator, then take turns downloading it to your micro:bit. You each type your own answers in your own copy of this guide.',
    'Your teacher can see this guide while you work. It saves by itself, so there is nothing to turn in.',
    'Stuck? 1) Reread the step. 2) Ask your partner. 3) Ask the <b>Code Coach</b> Gem for a hint (link on the Lesson 2 page). 4) Raise your hand.'])

g.callout('📌 QUICK REVIEW — study this page for the quiz',
          big='The inner loop runs all the way through for every step of the outer loop.',
          lines=['What to know:'], bullets=[
    'A <b>for loop</b> repeats its blocks while a <b>counter</b> variable counts: <b>for index from 0 to 4</b> runs 5 times, with index = 0, 1, 2, 3, 4.',
    'Using the counter inside the loop, like <b>plot x index y 0</b>, does something different each time: here, it lights the whole top row.',
    'A <b>nested loop</b> is a loop inside another loop. An outer loop for y and an inner loop for x visit all 25 LEDs: 5 × 5 = 25.',
    'To <b>trace</b> a loop, write down the counter values in order and what happens at each one.'])

g.key_words([
    ('loop', 'Blocks that repeat.', 'repeat 4 times'),
    ('variable', 'A named box that holds a value, like a number. The value can change.', 'index holds 0, then 1, then 2…'),
    ('counter', 'A variable a for loop changes each time it repeats. MakeCode names it index, but you can rename it.', 'index goes 0, 1, 2, 3, 4'),
    ('nested loop', 'A loop inside another loop.', 'for y … inside it, for x …'),
    ('trace', 'Follow code step by step and write down what happens.', 'y = 0, x = 0 → plot (0, 0); y = 0, x = 1 → plot (1, 0)'),
])

g.banner('Warm-up — 25 Squares')
g.question('How would you tell a friend to color every square of a 5 by 5 grid without naming all 25 squares?',
           'I would say…')

g.banner('Read This First — Counting Loops')
g.p('In Lesson 1, you needed one plot block for every LED. A smiley took about 8 blocks. The whole screen would take 25. A loop fixes that.')
g.p('The <b>for index from 0 to 4</b> block (in <b>Loops</b>) repeats 5 times. <b>What is index?</b> It’s just a name. MakeCode gives the loop a <b>variable</b> (a named box that holds a number) called <b>index</b>, and the loop changes the number in it each time: 0 the first time, then 1, 2, 3, 4. So index means “which time through the loop is this?” It starts at 0 because the micro:bit numbers its LEDs 0 to 4. If you plot <b>x index y 0</b> inside it, the loop plots (0, 0), (1, 0), (2, 0), (3, 0), (4, 0): the whole top row, with one plot block.')
g.p('Now put that loop <b>inside</b> another loop that counts y from 0 to 4. For y = 0 the inner loop lights row 0. Then y becomes 1 and the inner loop lights row 1. And so on. That’s a <b>nested loop</b>:')
g.table(['Outer loop (y)', 'Inner loop (x) runs…', 'LEDs plotted'], [
    ['y = 0', 'x = 0, 1, 2, 3, 4', '(0,0) (1,0) (2,0) (3,0) (4,0)'],
    ['y = 1', 'x = 0, 1, 2, 3, 4', '(0,1) (1,1) (2,1) (3,1) (4,1)'],
    ['…', '…', '…'],
], widths=[25, 30, 45])
g.callout('THE BIG IDEA', big='Two loops, one plot block, 25 LEDs.')

g.banner('Part 1 — One Loop, One Row')
g.steps([
    'Go to <b>makecode.microbit.org</b> (check that you’re signed in with Clever, top right) and start a <b>New Project</b> named <b>L2 Loops</b>.',
    'From <b>Loops</b>, drag <b>for index from 0 to 4</b> into <b>on start</b>. From <b>Led</b>, put a <b>plot x 0 y 0</b> inside the loop.',
    'Drag the round <b>index</b> variable out of the for block and drop it into the <b>x</b> slot of plot. From <b>Basic</b>, add <b>pause (ms) 100</b> after the plot so you can watch the order.',
    'Run it in the simulator, then download it to your micro:bit. Then change the plot so the loop lights the <b>middle column</b> instead. Then try the <b>bottom row</b>.'])
g.number('What did you put in the plot block for each one?')
g.table(['Goal', 'plot x … y …'], [
    ['Top row', 'x index, y 0'],
    ['Middle column', ''],
    ['Bottom row', ''],
], widths=[35, 65])

g.banner('Part 2 — Predict the Order')
g.p('Here is a nested loop. <b>Don’t build it yet.</b>')
g.table(None, [['<span style="font-family:Courier New">for y from 0 to 4<br>&nbsp;&nbsp;&nbsp;&nbsp;for x from 0 to 4<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;plot x x y y<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;pause 100</span>']])
g.callout('WORKED EXAMPLE', [
    'To <b>trace</b> a loop, you pretend to be the micro:bit. You don’t build anything. You go through the code one step at a time and write one row in a table each time the <b>plot</b> block runs: the value of each variable, and which LED lights.',
    'Here is a trace of the one loop from Part 1, <b>for index from 0 to 4</b> with <b>plot x index y 0</b> inside it:'])
g.table(['Order', 'index', 'LED (x, y)'], [
    ['1st', '0', '(0, 0)'],
    ['2nd', '1', '(1, 0)'],
    ['3rd', '2', '(2, 0)'],
    ['4th', '3', '(3, 0)'],
    ['5th', '4', '(4, 0)'],
], widths=[20, 30, 50])
g.p('A nested loop has two variables, so each row gets a y and an x. The rule: <b>the inner loop (x) counts all the way 0, 1, 2, 3, 4 before the outer loop (y) goes up by 1.</b> Then x starts over at 0. It works like a clock: the minute hand goes all the way around before the hour hand moves one step.')
g.number('Trace it. Which LEDs light 1st through 7th? Row 1 is done for you. Write one row each time the plot block runs.')
q3 = g.q
EX = ('#FFFFFF', '#8A8F99')
g.table(['Order', 'y', 'x', 'LED (x, y)'],
        [['1', '<i>0</i>', '<i>0</i>', '<i>(0, 0)</i>']] + [[str(i), '', '', ''] for i in range(2, 8)],
        widths=[15, 20, 20, 45], fills={(0, 1): EX, (0, 2): EX, (0, 3): EX})
g.question('Predict: if you swap the loops so x is the outer loop and y is the inner loop, what changes when it runs?',
           'I think it will light…')
g.callout('LOCK IN, THEN CHECK', [
    f'Once Questions {q3} and {q3 + 1} are done, open the Lesson 2 page and click <b>Check: Nested Order</b>. Don’t change your answers. Then build both versions and watch.'])
g.steps([
    'Make two new variables: click <b>Variables → Make a Variable</b> and make <b>x</b>, then <b>y</b>.',
    'Build the nested loop above. In each for block, click <b>index</b> and pick your new variable from the dropdown.',
    'Download it to your micro:bit and watch the order on the real LEDs. Then swap the loops, download again and compare.'])

g.p('Practice tracing with AI. The <b>Code Coach</b> Gem is a version of Gemini your teacher set up for this unit. It gives hints and asks questions, but it won’t write your code for you. Open it from the link on the lesson page.')
g.steps([
    'Open the <b>Code Coach</b> Gem. Type: <i>Give me a short nested loop for the micro:bit to trace. Don’t tell me the answer until I send mine.</i>',
    'Trace it on your own and send your answer: which LEDs light, in what order. Ask the Gem to check it.'])
g.question('Paste the loop the Gem gave you, your trace, and whether you were right.',
           'The loop… My trace… The Gem said…', lines=3, tag='gem')

g.banner('Part 3 — Make a Pattern')
g.p('Change your nested loop to light a <b>3 by 3 square in the center</b>: x from 1 to 3 and y from 1 to 3. The for block always starts at 0, so you’ll need some thinking: try a loop from 0 to 2 and plot at <b>x + 1</b>. Use the <b>+</b> block from <b>Math</b>.')
g.steps([
    'Build the center square, test it in the simulator, and download it to your micro:bit.',
    f'{cap(SHARE)}, and paste it under Question 6. Then {SCREENSHOT}, then click in the screenshot row under Question 6 and {PASTE}.'])
g.number('My center square.')
g.table(None, [
    ['<b>Share link</b>', ''],
    ['<b>Screenshot of my blocks</b>', ''],
    ['<b>How I got the loops to start at 1</b>', ''],
], widths=[35, 65])
g.callout('CHECK YOURSELF', checklist=[
    'Exactly 9 LEDs light in the center of your real micro:bit.',
    'Your program uses one plot block, inside two loops.'])
g.callout('DID YOU KNOW?', [
    'Your Chromebook screen draws pictures the same way, with nested loops over rows and columns of pixels. A 1920 by 1080 screen has over 2 million pixels, and it redraws them about 60 times a second.'])

g.banner('Wrap Up')
g.question('Your nested loop lit 25 LEDs with only one plot block. Explain how. Use the words outer loop and inner loop.',
           'The outer loop… For each of those, the inner loop…', lines=3)

g.callout('BEFORE YOU FINISH', checklist=[
    'Warm-up: Question 1 is answered.',
    'Part 1: Question 2 has the plot blocks for the middle column and bottom row.',
    'Part 2: Questions 3 and 4 have your trace and prediction, and you opened the check.',
    'Part 2: Question 5 has the Code Coach loop, your trace and whether you were right.',
    'Part 3: Question 6 has your share link and screenshot.',
    'Wrap Up: Question 7 uses the words outer loop and inner loop.'])

g.callout('DONE EARLY?', [
    'Make a “wipe” animation in a <b>forever</b> block: a nested loop that plots every LED one at a time, then a second nested loop that unplots them in the same order. Paste your link below.'])
g.response('My wipe animation link…')

g.build('g8-u1-l2')
