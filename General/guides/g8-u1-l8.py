# Grade 8 · Unit 1 · Lesson 8: Functions That Take Input. Build: python3 -I g8-u1-l8.py
# Built 2026-12-19 with the new Grade 8 rules (8th_CS/Planning/g8-guide-writing.md): Today you will, Builder/Reader,
# two Parts, a picture of every block, an "If it didn't work" box per Part, checks that end with the fix step.
# Part 1 = one parameter (drawRow(y)), Part 2 = two parameters (dot(x, y)) called from the buttons. Quiz 2 is next class.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from guide import Guide, SHARE, SCREENSHOT, PASTE, cap

g = Guide('Functions That Take Input', 8, 1, 'Code Studio', 8,
          'How can one function draw something different every time?', 'blue', ai=True)

EX = ('#FFFFFF', '#8A8F99')  # gray "done for you" cells


def code(*lines):
    """A block program shown as indented text."""
    pad = lambda s: s.replace('  ', '&nbsp;&nbsp;&nbsp;&nbsp;')
    g.table(None, [['<span style="font-family:Courier New">' + '<br>'.join(pad(l) for l in lines) + '</span>']])


g.callout('TODAY YOU WILL', bullets=[
    'Give a function a <b>parameter</b>, a blank you fill in each time you call it.',
    'Use one function to light any row of the micro:bit.',
    'Build a function with two parameters and call it from the buttons.'])

g.callout('HOW THIS WORKS', [
    'Work with your partner, in order. Keep the <b>Lesson 8</b> page of bro.dmcsemail.org open in another tab.',
    'You have two jobs. The <b>Builder</b> places the blocks on their Chromebook. The <b>Reader</b> reads each step out loud and checks every block against the picture. Switch jobs at Part 2. You share one micro:bit, and each of you types your own answers in your own guide.',
    'Stuck? First try the <b>If it didn’t work</b> box. Then ask your partner, then the <b>Code Coach</b> Gem (link on the lesson page). Then raise your hand.'])

g.callout('📌 QUICK REVIEW — study this page for the quiz',
          big='A parameter is a blank in a function. You fill it in each time you call it.',
          lines=['What to know:'], bullets=[
    'A <b>parameter</b> is a name in the function block, like <b>y</b> in <b>function drawRow (y)</b>. Inside the function, y stands for whatever number the call gives it.',
    'An <b>argument</b> is the value you put in the call. In <b>call drawRow [2]</b>, the argument is 2, so y is 2 this time.',
    'A function can have more than one parameter. In <b>call dot [1] [3]</b>, the first value goes to x and the second goes to y.'])

g.key_words([
    ('parameter', 'A name in a function that stands for a value the call fills in.', 'y in function drawRow (y)'),
    ('argument', 'The value you put in the call.', 'call drawRow 2: the argument is 2'),
    ('value', 'A number (or other piece of data) a block uses.', '0, 2 and 4 are values for y'),
])

g.banner('Warm-up — Same Order, Different Choice')
g.question('At a sandwich shop, the worker does the same steps every time: bread, filling, wrap it up. '
           'You only tell them one thing, like “turkey” or “ham.” Name another everyday job that does the same steps '
           'but changes because of one thing you tell it.',
           'The … does the same steps every time, but changes when I tell it…')

g.banner('Read This First — A Blank to Fill In')
g.p('In Lesson 7, your function did the exact same thing every time you called it. That’s useful, but what if you want '
    'the same steps with a small change, like lighting row 0 one time and row 4 the next?')
g.p('You give the function a <b>parameter</b>. A parameter is a blank with a name. Here is a function named '
    '<b>drawRow</b> with one parameter, <b>y</b>:')
g.img('mb-function-param', 210)
g.p('When you call the function, you fill in the blank. The number in the call is called the <b>argument</b>. '
    'Inside the function, y becomes that number:')
g.img('mb-call-param', 220)
g.p('Here is the whole program you’ll build. The loop counts index from 0 to 4 across the row. The plot block uses '
    '<b>y</b> for the row, so the call decides which row lights.')
g.img('g8-l8-drawrow', 380)
g.callout('WORKED EXAMPLE', [
    '<b>call drawRow [0]</b>. The argument is 0, so y is 0.',
    'The loop plots (0, 0), (1, 0), (2, 0), (3, 0), (4, 0). The <b>top row</b> lights.',
    'Same function, different argument: <b>call drawRow [3]</b> makes y = 3, so the fourth row from the top lights. (y goes <b>down</b>, starting at 0.)'])
g.callout('THE BIG IDEA', big='One function, many results: the argument fills in the blank.')

g.banner('Part 1 — One Parameter')
g.p('The Builder builds on their Chromebook. The Reader reads each step and checks the blocks against the pictures.')
g.steps([
    'Go to <b>makecode.microbit.org</b>. Check that you’re signed in with Clever (top right).',
    'Click <b>New Project</b>. Name it <b>L8 Rows</b>.',
    'Drag the <b>forever</b> block onto the list of drawers to delete it. You won’t need it today.',
    'Click <b>Advanced</b> (at the bottom of the drawer list), then <b>Functions</b>. Click <b>Make a Function…</b>',
    'In the box, click the word <b>doSomething</b> and type <b>drawRow</b>.',
    'Under <b>Add a parameter</b>, click <b>Number</b>. A red <b>num</b> appears on the block. Click <b>num</b> and type <b>y</b>. Click <b>Done</b>.'])
g.p('Your function block looks like this:')
g.img('mb-function-param', 210)
g.steps([
    'Click <b>Loops</b>. Drag <b>for index from 0 to 4</b> into the drawRow function.',
    'Click <b>Led</b>. Drag <b>plot x [0] y [0]</b> inside the for block.',
    'Drag the round <b>index</b> from the top of the for block onto the 0 after x.',
    'Drag the red <b>y</b> from the top of the function block onto the 0 after y. (Dragging it makes a copy.)'], start=7)
g.p('Now call it. Click <b>Advanced › Functions</b> again. Drag this block into <b>on start</b>:')
g.img('mb-call-param', 220)
g.steps([
    'Click the number in the call block and type <b>0</b>. Check that your blocks match the program picture in Read This First.',
    'Before you look at the simulator, write your prediction for each call in the table below.',
    'Watch the simulator. Write what lit up in the <b>0</b> row.',
    'Change the argument to <b>4</b>. Watch and write what lit up. Then change it to <b>2</b>. Watch and write again.',
    'Download it to your micro:bit.'], start=11)
q2 = g.number('Predict, then test. Row 1’s prediction is done for you.')
g.table(['The call', 'My prediction: which LEDs light?', 'What the simulator showed'],
        [['call drawRow [0]', '<i>The top row: (0, 0) to (4, 0)</i>', ''],
         ['call drawRow [4]', '', ''],
         ['call drawRow [2]', '', '']],
        widths=[25, 40, 35], fills={(0, 1): EX})
g.callout('✅ CHECK YOUR ANSWER', [
    f'When Question {q2} is done, open the Lesson 8 page and click <b>Check: One Parameter</b>. If you missed something, add one sentence saying what you see now.'])
g.callout('IF IT DIDN’T WORK', bullets=[
    '<b>Nothing lights?</b> A function does nothing until it is called. Check that <b>call drawRow</b> is inside <b>on start</b>.',
    '<b>Only one LED lights?</b> The plot block needs the round <b>index</b> after x, not a number.',
    '<b>A column lights instead of a row?</b> x and y are swapped. x gets <b>index</b>. y gets the function’s <b>y</b>.'])

g.banner('Part 2 — Two Parameters')
g.p('Switch jobs: the other partner is the Builder now.')
g.p('A function can have more than one parameter. This one is named <b>dot</b>. It clears the screen, then lights '
    'one LED at (x, y). Both buttons call it with different arguments. The first value in the call goes to <b>x</b>, '
    'and the second goes to <b>y</b>.')
g.img('g8-l8-dot', 380)
g.callout('WORKED EXAMPLE', [
    'Press A: <b>call dot [1] [3]</b>. x is 1 and y is 3, so the dot lights at (1, 3): the second LED from the left, in the fourth row from the top.'])
g.steps([
    'Click <b>Home</b>, then <b>New Project</b>. Name it <b>L8 Dot</b>. Delete the <b>forever</b> block.',
    'Click <b>Advanced › Functions</b>, then <b>Make a Function…</b> Name it <b>dot</b>.',
    'Click <b>Number</b>. Rename <b>num</b> to <b>x</b>. Click <b>Number</b> again and rename the new one to <b>y</b>. Click <b>Done</b>.',
    'Click <b>Basic</b>, then <b>… more</b>. Drag <b>clear screen</b> into the dot function.',
    'Click <b>Led</b>. Drag <b>plot x [0] y [0]</b> under clear screen.',
    'Drag the red <b>x</b> from the function block onto the 0 after x. Drag the red <b>y</b> onto the 0 after y.'])
g.block('Input', 'drag <b>on button A pressed</b> onto an empty spot. Then drag a second one and change its <b>A</b> to <b>B</b>:', 'mb-on-button', 180)
g.steps([
    'Click <b>Advanced › Functions</b>. Drag <b>call dot</b> into on button A pressed. Type <b>1</b> and <b>3</b>.',
    'Drag another <b>call dot</b> into on button B pressed. Type <b>3</b> and <b>1</b>.',
    'Fill in the first two columns of the table below before you test.',
    'In the simulator, press A, then B. Then download it and press the real buttons.',
    f'{cap(SHARE)}. Paste it under Question 4.',
    f'{cap(SCREENSHOT)}. Click in the screenshot row under Question 4 and {PASTE}.'], start=7)
q3 = g.number('Predict where the dot appears, then test. The A row’s prediction is done for you.')
g.table(['Button', 'The call', 'My prediction (x, y)', 'What the micro:bit showed'],
        [['A', 'call dot [1] [3]', '<i>(1, 3)</i>', ''],
         ['B', 'call dot [3] [1]', '', '']],
        widths=[12, 28, 25, 35], fills={(0, 2): EX})
g.callout('✅ CHECK YOUR ANSWER', [
    f'When Question {q3} is done, open the Lesson 8 page and click <b>Check: Two Parameters</b>. If you missed something, add one sentence saying what you see now.'])
g.number('My dot program.')
g.table(None, [
    ['<b>Share link</b>', ''],
    ['<b>Screenshot of my blocks</b>', ''],
], widths=[35, 65])
g.callout('CHECK YOURSELF', checklist=[
    'Button A and button B light the dot in two different places on your real micro:bit.',
    'Your program has only one plot block, inside the dot function.'])
g.callout('IF IT DIDN’T WORK', bullets=[
    '<b>The dot is in the wrong place?</b> x goes across and y goes down. The first value in the call is x.',
    '<b>The old dot stays on?</b> <b>clear screen</b> must be the first block inside dot.',
    '<b>A button does nothing?</b> Check that <b>call dot</b> is inside that button’s block, not loose on the screen.'])

g.callout('DID YOU KNOW?', [
    'The blocks you’ve used all along take arguments. <b>plot x [2] y [2]</b> is a function someone else wrote, with two parameters. You fill in the values every time you use it.'])

g.callout('HEADS UP', [
    '<b>Quiz 2</b> is next class. It covers Lessons 6 to 8: the bug routine, functions, calls and parameters. Study the Quick Review and Key Words in each guide, or open the <b>Unit 1 study guide</b> on the website.'])

g.banner('Wrap Up')
g.question('Explain the difference between a parameter and an argument. Use your drawRow function as the example.',
           'In drawRow, the parameter is… The argument is… When I call drawRow [4]…', lines=3)

g.callout('BEFORE YOU FINISH', checklist=[
    'Warm-up: Question 1 is answered.',
    'Part 1: Question 2 has a prediction and a result for every call, and you opened the check.',
    'Part 2: Question 3 has your predictions and results, and you opened the check. Question 4 has your share link and screenshot.',
    'Wrap Up: Question 5 explains parameter and argument with drawRow.'])

g.callout('DONE EARLY?', [
    'Pick one. Write what you did below.',
    '<b>A.</b> Make a <b>drawColumn (x)</b> function that lights one whole column. Call it from on start with two different arguments.',
    '<b>B.</b> Add a third parameter to dot named <b>wait</b>. Put <b>pause (ms) [wait]</b> after the plot block, then call dot with a different wait from each button.',
    '<b>C.</b> Open the <b>Code Coach</b> Gem. Type: <i>Quiz me on parameters and arguments. Give me 3 micro:bit function calls, one at a time, and ask me which LEDs light. Tell me if I’m right.</i>'])
g.response('I picked… What happened…')

g.build('g8-u1-l8')
