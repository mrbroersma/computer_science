# Grade 8 · Unit 1 · Lesson 7: Write It Once. Build: python3 -I g8-u1-l7.py
# Written 2026-12-19 in the new Grade 8 shape (8th_CS/Planning/g8-guide-writing.md).
# Part 1 = spot the repeated blocks, make a function (flashBox) and call it from two buttons.
# Part 2 = change the function once and watch both buttons change.
# Pictures: bro/img/blocks/g8-l7-repeat.png, g8-l7-function.png, mb-function.png, mb-call.png.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from guide import Guide, SHARE, SCREENSHOT, PASTE, cap

g = Guide('Write It Once', 8, 1, 'Code Studio', 7,
          'Why do programmers turn repeated code into a function?', 'blue', ai=True)

EX = ('#FFFFFF', '#8A8F99')  # gray "done for you" cells

g.callout('TODAY YOU WILL', bullets=[
    'Spot blocks that repeat in a program.',
    'Make a function and call it from two buttons.',
    'Change the function once and watch both buttons change.'])

g.callout('HOW THIS WORKS', [
    'Work with your partner, in order. Keep the <b>Lesson 7</b> page of bro.dmcsemail.org open in another tab.',
    'You have two jobs. The <b>Builder</b> places the blocks on their Chromebook. The <b>Reader</b> reads each step out loud and checks every block against the picture. Switch jobs at Part 2. You share one micro:bit, and each of you types your own answers in your own guide.',
    'Stuck? First try the <b>If it didn’t work</b> box. Then ask your partner, then the <b>Code Coach</b> Gem (link on the lesson page). Then raise your hand.'])

g.callout('📌 QUICK REVIEW — study this page for the quiz',
          big='Write it once in a function. Call it wherever you need it.',
          lines=['What to know:'], bullets=[
    'A <b>function</b> is a group of blocks with a name. It lives in <b>Advanced › Functions</b>.',
    'To <b>define</b> a function is to build it: give it a name and put blocks inside.',
    'To <b>call</b> a function is to run it. One change inside the function changes every place that calls it.'])

g.key_words([
    ('function', 'A group of blocks with a name, so you can use them again.', 'function flashBox'),
    ('define', 'To build a function: name it and put the blocks inside.', 'Put show leds, pause and clear screen in flashBox'),
    ('call', 'To run a function from somewhere else in the program.', 'call flashBox in on button A pressed'),
])

g.banner('Warm-up — Say It Once')
g.question('Three friends ask how to get from the gym to the art room. The directions have 5 steps. What’s an easier way than saying all 5 steps three times?',
           'An easier way would be…')

g.banner('Read This First — What Is a Function?')
g.p('Look at this program. Button A flashes a box, then shows a heart. Button B flashes the same box, then shows a smiley.')
g.img('g8-l7-repeat', 300)
g.p('Three blocks are the same in both buttons: <b>show leds</b> (the box), <b>pause (ms) 500</b> and <b>clear screen</b>. If you want a bigger box, you have to change it in two places. Miss one, and you have a bug.')
g.p('A <b>function</b> fixes that. A function is a group of blocks with a name. You <b>define</b> it once: give it a name and put the blocks inside. Then you <b>call</b> it, which means run it, from anywhere in your program.')
g.p('Functions are in <b>Advanced › Functions</b>. Click <b>Advanced</b> at the bottom of the list of categories, then <b>Functions</b>. A new function looks like this:')
g.img('mb-function', 170)
g.p('Once you make one, a <b>call</b> block shows up in the same drawer. It looks like this, with your function’s name in it:')
g.img('mb-call', 160)
g.callout('YOU MAY HAVE SEEN THIS', [
    'You may have seen this in Game Lab: a function like <b>drawBackground()</b> that you wrote once and then used inside the draw loop.'])
g.callout('WORKED EXAMPLE', [
    'Here is the same program with a function named <b>flashBox</b>. The three repeated blocks moved into it. Each button now has <b>call flashBox</b> and then its own picture.'])
g.img('g8-l7-function', 380)
g.callout('THE BIG IDEA', big='Write it once in a function. Call it wherever you need it.')

g.banner('Part 1 — Make a Function')
g.number('Look at the first program in Read This First (the one without a function). Fill in the table.')
q2 = g.q
g.table(['Question', 'My answer'], [
    ['Which blocks are the same in both buttons?', ''],
    ['To make the box bigger, how many places would you change?', ''],
    ['With flashBox, how many places would you change?', ''],
], widths=[55, 45])
g.callout('✅ CHECK YOUR ANSWER', [
    f'When Question {q2} is done, open the Lesson 7 page and click <b>Check: Spot the Repeat</b>. If you missed something, add one sentence saying what you see now.'])
g.p('Now build the version with a function.')
g.steps([
    'Go to <b>makecode.microbit.org</b>. Check that you’re signed in with Clever (top right).',
    'Click <b>New Project</b>. Name it <b>L7 Functions</b>.',
    'Click <b>Advanced</b> at the bottom of the list of categories. Click <b>Functions</b>. Click <b>Make a Function…</b>',
    'Click the name <b>doSomething</b> and type <b>flashBox</b>. Click <b>Done</b>. A <b>function flashBox</b> block appears.',
    'Click <b>Basic</b>. Drag <b>show leds</b> into function flashBox. Click the squares to draw the box from the picture.',
    'Click <b>Basic</b>. Drag <b>pause (ms) 100</b> under show leds. Type <b>500</b>.',
    'Click <b>Basic</b>, then <b>… more</b>. Drag <b>clear screen</b> under pause.',
    'Click <b>Input</b>. Drag <b>on button A pressed</b> onto an empty spot.',
    'Click <b>Advanced › Functions</b>. Drag <b>call flashBox</b> into on button A pressed.',
    'Click <b>Basic</b>. Drag <b>show icon</b> under call flashBox. Leave it on the heart.',
    'Click <b>Input</b>. Drag another <b>on button A pressed</b> onto an empty spot. Click the <b>A</b> and pick <b>B</b>.',
    'Drag <b>call flashBox</b> into it, then <b>show icon</b> under it. Pick the <b>smiley</b>.',
    'Reader: check your blocks against the WORKED EXAMPLE picture.',
    'Test A and B in the simulator. Then download it to your micro:bit and press the real buttons.'])
g.number('What happened when you pressed each button on the real micro:bit?')
g.table(['Button', 'What I saw'], [
    ['A', ''],
    ['B', ''],
], widths=[20, 80])
g.callout('IF IT DIDN’T WORK', bullets=[
    'Can’t find Functions? Click <b>Advanced</b> at the very bottom of the list of categories. Functions is the first drawer under it.',
    'No <b>call flashBox</b> block in the drawer? Make the function first, and check its name.',
    'The button shows its picture but no box? The box blocks must be <b>inside</b> function flashBox, and the button needs <b>call flashBox</b>.'])

g.banner('Part 2 — Change It Once')
g.p('Switch jobs now. Here is where a function pays off. You will change the box in <b>one</b> place.')
g.number('Predict, then test.')
q4 = g.q
g.table(['', 'My answer'], [
    ['<b>Predict:</b> if you change the box inside flashBox to a big square around the edge, what will button A show? Button B?', ''],
    ['<b>What happened</b> on the real micro:bit', ''],
    ['<b>How many places did you change?</b>', ''],
], widths=[55, 45])
g.steps([
    'Write your prediction in Question 4 first.',
    'In <b>function flashBox</b>, click the squares in show leds to draw a big square around the edge of the grid. Turn the small box off.',
    'Don’t touch the button blocks. Test A and B in the simulator.',
    'Download it to your micro:bit. Press A, then B. Finish Question 4.',
    f'{cap(SHARE)}. Paste it under Question 5.',
    f'{cap(SCREENSHOT)}. Click in the screenshot row under Question 5 and {PASTE}.'])
g.number('My L7 Functions program.')
g.table(None, [
    ['<b>Share link</b>', ''],
    ['<b>Screenshot of my blocks</b>', ''],
], widths=[35, 65])
g.callout('CHECK YOURSELF', checklist=[
    'Both buttons flash the new big square, then show their own picture.',
    'You changed the square in only one place.'])
g.callout('IF IT DIDN’T WORK', bullets=[
    'Only one button changed? You may have two show leds blocks. There should be only one, inside flashBox.',
    'The square flashes too fast to see? Check that pause is 500 and sits <b>between</b> show leds and clear screen.',
    'The real micro:bit shows the old box? Click <b>Download</b> again.'])

g.callout('DID YOU KNOW?', [
    'MakeCode is built from functions too. When you drag <b>show icon</b>, you’re calling a function that a programmer wrote once, and millions of students call it every day.'])

g.banner('Wrap Up')
g.question('Explain <b>define</b> and <b>call</b> using flashBox. Why is one function better than the same blocks in two places?',
           'I defined flashBox by… I called it from… One function is better because…', lines=3)

g.callout('BEFORE YOU FINISH', checklist=[
    'Warm-up: Question 1 is answered.',
    f'Part 1: Question {q2} is filled in and you opened the check. Question {q2 + 1} says what each button did.',
    f'Part 2: Question {q4} has your prediction and what happened. Question {q4 + 1} has your share link and screenshot.',
    f'Wrap Up: Question {q4 + 2} uses the words define and call.'])

g.callout('DONE EARLY?', [
    'Pick one. Write what you did below.',
    '<b>A.</b> Make a second function, <b>flashX</b>, that flashes an X. Call it from <b>on button A+B pressed</b>.',
    '<b>B.</b> Make flashBox flash three times: put <b>for index from 0 to 2</b> around the blocks inside it. Now how many places did you change?',
    '<b>C.</b> Open the <b>Code Coach</b> Gem. Type: <i>Quiz me with 3 questions about defining and calling functions in MakeCode. One at a time, and tell me if I’m right.</i>'])
g.response('I picked… What happened…')

g.build('g8-u1-l7')
