# Grade 8 · Unit 1 · Lesson 2: Loops Inside Loops. Build: python3 -I g8-u1-l2.py
# Rewritten 2026-12-09 in the "Keep it simple" style: students have never coded before.
# The teacher added a MakeCode screenshot beside the first code box in the Doc itself (draft
# 1B9qg9k7zdRGLDKUrW_i1sZCtOvaGBHTG3SZJWFMswJQ). Edit that Doc in place; re-uploading this file would drop it.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from guide import Guide, SHARE, SCREENSHOT, PASTE, cap

g = Guide('Loops Inside Loops', 8, 1, 'Code Studio', 2,
          'How can two loops work together to cover a whole grid?', 'blue', ai=True)

EX = ('#FFFFFF', '#8A8F99')  # gray "done for you" cells


def code(*lines):
    """A block program shown as indented text."""
    pad = lambda s: s.replace('  ', '&nbsp;&nbsp;&nbsp;&nbsp;')
    g.table(None, [['<span style="font-family:Courier New">' + '<br>'.join(pad(l) for l in lines) + '</span>']])


g.callout('HOW THIS WORKS', [
    'Work with your partner, in order. Keep the <b>Lesson 2</b> page of cs.dmcsemail.org open in another tab.',
    'Partner A reads out loud. Switch readers each Part. You each build on your own Chromebook and type in your own guide. You share one micro:bit.',
    'Stuck? Reread the step. Ask your partner. Ask the <b>Code Coach</b> Gem (link on the lesson page). Then raise your hand.'])

g.callout('📌 QUICK REVIEW — study this page for the quiz',
          big='A loop repeats. A loop inside a loop can cover a whole grid.',
          lines=['What to know:'], bullets=[
    'A <b>loop</b> repeats the blocks inside it. <b>for index from 0 to 4</b> repeats 5 times.',
    '<b>index</b> is a <b>variable</b>: a name for a number that changes. It is 0, then 1, 2, 3, 4.',
    'In a <b>nested loop</b>, the inner loop counts all the way before the outer loop goes up by 1.'])

g.key_words([
    ('loop', 'Blocks that repeat.', 'for index from 0 to 4 repeats 5 times'),
    ('variable', 'A name for a number that can change.', 'index is 0, then 1, then 2…'),
    ('nested loop', 'A loop inside another loop.', 'a for x loop inside a for y loop'),
    ('trace', 'A table that shows what code does, one row each time it repeats.', '1st time: index = 0, LED (0, 0)'),
])

g.banner('Warm-up — 25 Squares')
g.question('How would you tell a friend to color every square of a 5 by 5 grid without naming all 25 squares?',
           'I would say…')

g.banner('Read This First — What Is a Loop?')
g.p('In Lesson 1, you used one plot block for each LED. Lighting all 25 LEDs would take 25 blocks. A <b>loop</b> can do it with one.')
g.p('A loop repeats the blocks inside it. Here is a loop:')
code('for index from 0 to 4', '  plot x [index] y [0]')
g.p('This loop repeats 5 times. <b>index</b> is a <b>variable</b>. A variable is a name for a number that can change.')
g.p('Here, index counts. It is 0 the first time, 1 the second time, then 2, 3 and 4. It starts at 0 because the LEDs are numbered 0 to 4, like in Lesson 1.')
g.p('The plot block uses index for x. (The [ ] are the blanks in the block. Whatever is in the blank after x is the x number.) So each time, it lights a different LED:')
g.table(['Time through the loop', 'index', 'LED (x, y)'], [
    ['1st', '0', '(0, 0)'],
    ['2nd', '1', '(1, 0)'],
    ['3rd', '2', '(2, 0)'],
    ['4th', '3', '(3, 0)'],
    ['5th', '4', '(4, 0)'],
], widths=[40, 20, 40])
g.p('This table is called a <b>trace</b>. It shows what the code does, one row each time the loop repeats. Together, the 5 LEDs make the top row.')
g.callout('THE BIG IDEA', big='One plot block inside a loop can light many LEDs.')

g.banner('Part 1 — One Loop')
g.steps([
    'Go to <b>makecode.microbit.org</b>. Check that you’re signed in with Clever (top right).',
    'Click <b>New Project</b>. Name it <b>L2 Loops</b>.',
    'Click <b>Loops</b>. Drag <b>for index from 0 to 4</b> into <b>on start</b>.',
    'Click <b>Led</b>. Drag <b>plot x [0] y [0]</b> inside the for block.',
    'Drag the round <b>index</b> from the top of the for block. Drop it on the <b>0</b> after x in the plot block.',
    'Click <b>Basic</b>. Drag <b>pause (ms) 100</b> under the plot block. This slows it down so you can watch.',
    'Watch the simulator. The top row lights one LED at a time, left to right, just like the trace.'])
g.p('<b>New to tracing?</b> Open the <a href="https://docs.google.com/presentation/d/1G1_PQAa7ke2XoSc4yf39sLA8XARC6IwZmV-Oi_byWG4/edit?usp=sharing">How to Trace Code slides</a> first. Now you try a trace. Here is a different loop. <b>Don’t build it yet.</b>')
code('for index from 0 to 4', '  plot x [2] y [index]')
g.number('Trace this loop. Rows 1 and 2 are done for you.')
g.table(['Time through the loop', 'index', 'LED (x, y)'],
        [['1st', '<i>0</i>', '<i>(2, 0)</i>'], ['2nd', '<i>1</i>', '<i>(2, 1)</i>'], ['3rd', '', ''], ['4th', '', ''], ['5th', '', '']],
        widths=[40, 20, 40], fills={(0, 1): EX, (0, 2): EX, (1, 1): EX, (1, 2): EX})
g.steps([
    'Change your plot block to match: put <b>2</b> after x and drag <b>index</b> after y.',
    'Watch the simulator. Then download it to your micro:bit.'], start=8)
g.question('Did the LEDs match your trace? What shape did they make?',
           'The LEDs made… My trace matched / didn’t match because…')

g.banner('Part 2 — A Loop Inside a Loop')
g.p('One loop lit one line. To light all 5 rows, put a loop <b>inside</b> another loop. That is a <b>nested loop</b>.')
code('for y from 0 to 4', '  for x from 0 to 4', '    plot x [x] y [y]')
g.p('The <b>outer loop</b> counts y (the row). The <b>inner loop</b> counts x (across the row).')
g.p('Here is the rule: <b>the inner loop counts all the way from 0 to 4 before the outer loop goes up by 1.</b> Then the inner loop starts over at 0.')
g.p('It works like a clock. The minute hand goes all the way around. Then the hour hand moves one step.')
g.number('Trace the nested loop. Which LEDs light 1st through 7th? Rows 1 to 3 are done for you.')
q4 = g.q
g.table(['Order', 'y (outer loop)', 'x (inner loop)', 'LED (x, y)'],
        [['1st', '<i>0</i>', '<i>0</i>', '<i>(0, 0)</i>'], ['2nd', '<i>0</i>', '<i>1</i>', '<i>(1, 0)</i>'], ['3rd', '<i>0</i>', '<i>2</i>', '<i>(2, 0)</i>']]
        + [[n, '', '', ''] for n in ['4th', '5th', '6th', '7th']],
        widths=[20, 15, 15, 50], fills={(r, c): EX for r in range(3) for c in (1, 2, 3)})
g.p('Hint: y stays 0 while x counts 0, 1, 2, 3, 4. What happens after x reaches 4?', italic=True, color='#4A4F5E')
g.callout('LOCK IN, THEN CHECK', [
    f'When Question {q4} is done, open the Lesson 2 page and click <b>Check: Nested Order</b>. Don’t change your answer.'])
g.p('Now build it and watch the order.')
g.steps([
    'Delete the blocks inside <b>on start</b>: drag them back onto the list of categories.',
    'Click <b>Variables</b>, then <b>Make a Variable</b>. Name it <b>y</b>.',
    'Make another variable. Name it <b>x</b>.',
    'Click <b>Loops</b>. Drag a <b>for index from 0 to 4</b> into <b>on start</b>. This is the outer loop.',
    'Click the word <b>index</b> on it. Pick <b>y</b> from the list.',
    'Drag a second <b>for index from 0 to 4</b> inside the first one. This is the inner loop.',
    'Click the word <b>index</b> on it. Pick <b>x</b>.',
    'Click <b>Led</b>. Drag <b>plot x [0] y [0]</b> inside the inner loop.',
    'Click <b>Variables</b>. Drag <b>x</b> onto the 0 after x. Drag <b>y</b> onto the 0 after y.',
    'Click <b>Basic</b>. Drag <b>pause (ms) 100</b> under the plot block.',
    'Watch the simulator. Then download it to your micro:bit.',
    'Check your trace in Debug mode. Under the simulator, click the <b>bug button 🐞</b>. The top of the screen turns purple and says Debug Mode.',
    'Click <b>Step</b> (top of the middle panel). The block that runs next gets a yellow outline. The <b>Variables</b> list shows what y and x are right now.',
    'Keep clicking <b>Step</b>. Each time the plot block has the yellow outline, look at y and x. Do they match the next row of your trace in Question 4?',
    'Click the bug button again to leave Debug mode.'])
g.question('Did the LEDs light in the order you traced? If not, which row of your trace was different?',
           'They lit… My trace was right / different at…')

g.banner('Part 3 — Change the Size')
g.p('You can change the last number in a for block. <b>for x from 0 to 2</b> counts 0, 1, 2. That is 3 times, not 5.')
g.steps([
    'In the <b>inner</b> loop (x), change the 4 to <b>2</b>. Watch the simulator.',
    'In the <b>outer</b> loop (y), change the 4 to <b>2</b>. Watch the simulator.',
    'Download it to your micro:bit.',
    f'{cap(SHARE)}. Paste it under Question 6.',
    f'{cap(SCREENSHOT)}. Click in the screenshot row under Question 6 and {PASTE}.'])
g.number('My smaller pattern.')
g.table(None, [
    ['<b>What lit up when I changed only the inner loop</b>', ''],
    ['<b>What lit up when I changed both loops</b>', ''],
    ['<b>Share link</b>', ''],
    ['<b>Screenshot of my blocks</b>', ''],
], widths=[45, 55])
g.callout('CHECK YOURSELF', checklist=[
    'Exactly 9 LEDs light, in a square in the top-left corner of your real micro:bit.',
    'Your program has only one plot block.'])
g.callout('DID YOU KNOW?', [
    'Your Chromebook screen is a grid of over 2 million tiny lights called pixels. The computer uses nested loops over its rows and columns to draw them, about 60 times a second.'])

g.banner('Wrap Up')
g.question('Your nested loop lit 25 LEDs with only one plot block. Explain how. Use the words outer loop and inner loop.',
           'The outer loop counts… For each one, the inner loop…', lines=3)

g.callout('BEFORE YOU FINISH', checklist=[
    'Warm-up: Question 1 is answered.',
    'Part 1: Question 2 has your trace. Question 3 says what shape the LEDs made.',
    'Part 2: Question 4 has your trace, and you opened the check. Question 5 says if your trace matched.',
    'Part 3: Question 6 has what lit up, your share link and your screenshot.',
    'Wrap Up: Question 7 uses the words outer loop and inner loop.'])

g.callout('DONE EARLY?', [
    'Pick one. Write what you did below.',
    '<b>A.</b> Swap the loops so x is the outer loop and y is the inner loop. What order do the LEDs light now?',
    '<b>B.</b> Open the <b>Code Coach</b> Gem. Type: <i>Give me a short nested loop to trace. Don’t tell me the answer until I send mine.</i> Trace it, then ask the Gem to check.',
    '<b>C.</b> Light a 3 by 3 square in the <b>center</b>. Hint: the for block always starts at 0, so plot at <b>x + 1</b> and <b>y + 1</b> (the + block is in <b>Math</b>).'])
g.response('I picked… What happened…')

g.build('g8-u1-l2')
