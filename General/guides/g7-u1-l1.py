# Grade 7 · Unit 1 · Lesson 1: Your First Program. Build: python3 -I g7-u1-l1.py
# Plan: 7th_CS/Planning/g7-unit1-overview.md (approved 2026-12-13). Key words match review.words in cs/grades/g7.js.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from guide import Guide, SHARE, SCREENSHOT, PASTE, cap

GRAY = ('#F1F2F4', '#6B7280')  # filled-in example row

g = Guide('Your First Program', 7, 1, 'Sensing the School', 1,
          'How does a tiny computer show us something?', 'teal')

g.callout('HOW THIS WORKS', [
    'You and your partner work through this guide in order. Keep the <b>Lesson 1</b> page of bro.dmcsemail.org open in another tab.',
    'Partner A reads each step out loud. Switch readers at the start of each Part. You each build your own program on your own Chromebook. Your pair shares one micro:bit and takes turns with it. You each type your own answers in your own copy of this guide.',
    'Your teacher can see this guide while you work. It saves by itself, so there is nothing to turn in.',
    'Stuck? 1) Reread the step. 2) Ask your partner. 3) Check the lesson page. 4) Raise your hand.'])

g.callout('📌 QUICK REVIEW — study this page for the quiz',
          big='A program is a list of instructions. You test it in the simulator, then download it to the real micro:bit.',
          lines=['What to know:'], bullets=[
    'A <b>program</b> runs its blocks in order, from top to bottom.',
    'The <b>simulator</b> is a pretend micro:bit on the screen. Test there first.',
    'When the real micro:bit doesn’t work, <b>troubleshoot</b>: follow the checklist one step at a time.'])

g.key_words([
    ('micro:bit', 'A tiny computer with 25 lights, two buttons and sensors.', 'The board your pair shares in class'),
    ('program', 'A list of instructions a computer follows in order.', 'show icon ♥, then show string "Hi"'),
    ('simulator', 'A pretend micro:bit on the screen for testing your code.', 'The micro:bit picture on the left side of MakeCode'),
    ('download', 'Copy your program from the computer onto the micro:bit.', 'Click Download, and the heart shows on the real board'),
    ('troubleshoot', 'Find and fix a problem one step at a time.', 'Checking the cable before trying a new micro:bit'),
])

g.banner('Warm-up — Computers That Show Things')
g.question('Name a device at home that shows you something with lights or a small screen. What does it show you?',
           'A … shows me …')

g.banner('Read This First — What Is a Program?')
g.p('The <b>micro:bit</b> is a computer smaller than a credit card. It has 25 tiny lights on the front, two buttons and sensors.')
g.p('A computer only does what it is told. A <b>program</b> is the list of instructions you give it. The computer follows them in order, from top to bottom.')
g.p('You build programs in <b>MakeCode</b>, a free website. You snap blocks together instead of typing code. MakeCode has a <b>simulator</b>: a picture of a micro:bit that runs your program right on the screen.')
g.p('When it works in the simulator, you <b>download</b> it. That copies the program onto the real micro:bit.')
g.callout('WORKED EXAMPLE', [
    'Here is a program with two blocks inside <b>on start</b>. “On start” means: run these blocks once, when the micro:bit turns on.'])
g.table(['Block (in order)', 'What the micro:bit does'], [
    ['1. <b>show icon</b> ♥', 'A heart lights up on the 25 lights.'],
    ['2. <b>show string</b> "Hi"', 'The heart goes away. The letters H and i scroll across, one at a time.'],
], widths=[40, 60])
g.p('Swap the two blocks, and the order on the micro:bit swaps too: first "Hi", then the heart.')
g.callout('THE BIG IDEA', big='A computer follows your instructions exactly, in order. Nothing more, nothing less.')

g.banner('Part 1 — Build and Test in the Simulator')
g.steps([
    'Open a new tab and go to <b>makecode.microbit.org</b>.',
    'Click <b>Sign In</b> at the top right. Choose <b>Clever</b> and log in with your school account.',
    'Click <b>New Project</b>. Name it <b>L1 First Program</b> and your first name. Click <b>Create</b>.',
    'You see two blocks: <b>on start</b> and <b>forever</b>. Today you only use on start.',
    'Click <b>Basic</b> in the list of block types. Drag a <b>show icon</b> block into <b>on start</b>.',
    'Click the heart on the block. Pick any picture you like.',
    'Drag a <b>show string</b> block under show icon, inside on start.',
    'Click the word <b>"Hello!"</b> on the block. Type your first name.',
])
q2 = g.number('Before you look at the simulator, <b>predict</b> what will happen. Then look at the simulator on the left and write what it shows. Click the small restart arrow under the simulator to see it again. The first row is filled in as an example.')
g.table(['', 'My prediction', 'What the simulator showed'], [
    ['<b>Example:</b> heart, then "Hi"', 'A heart, then Hi', 'A heart, then H and i scrolled across'],
    ['<b>My program</b>', '', ''],
], widths=[28, 36, 36], fills={(0, c): GRAY for c in range(3)})
g.question('Drag your show string block <b>above</b> show icon. What changed in the simulator, and why?',
           'Now the simulator shows … first, because …')
g.callout('CHECK YOURSELF', checklist=[
    'Your picture and your name both show in the simulator.',
    'You can explain why swapping the blocks changes the order.'])

g.banner('Part 2 — Download and Troubleshoot')
g.p('Now send your program to the real micro:bit. Sometimes this doesn’t work the first time. That’s normal! When it doesn’t, you <b>troubleshoot</b>: you follow a checklist, one step at a time, until it works.')
g.steps([
    'Plug your micro:bit into your Chromebook with the USB cable.',
    'Click the <b>…</b> next to the purple <b>Download</b> button. Choose <b>Connect device</b>. Follow the steps on the screen.',
    'Click <b>Download</b>. Watch the real micro:bit.',
    'Unplug the cable. Give the micro:bit and cable to your partner. They do Steps 9 to 11 with their program.',
], start=9)
g.question('Did the real micro:bit show the same thing as the simulator? If not, what was different?',
           'The real micro:bit …')
g.p('<b>The troubleshooting checklist.</b> Use it any time your program doesn’t show up on the micro:bit. Try the steps in order. Stop when it works. It is also on the Lesson 1 page.')
g.callout('HEADS UP', [
    '1. Is the USB cable pushed in at both ends? Does the small light on the back of the micro:bit come on?',
    '2. Did you click Download, and does MakeCode say the micro:bit is connected? If not, connect it again.',
    '3. If the download saved as a file instead, drag the .hex file onto the MICROBIT drive in the Files app.',
    '4. Is it the right program? Check the project name in MakeCode.',
    '5. Press the reset button on the back of the micro:bit.',
    '6. Try another cable, then another micro:bit. If it still doesn’t work, write down what you tried and ask your teacher.'])
q5 = g.number('Fill in the troubleshooting log for your pair. Write one row for each problem you had. If everything worked the first time, write <b>It worked the first time</b> in the first row. The gray row is an example.')
g.table(['What went wrong', 'Checklist step that fixed it', 'What we did'], [
    ['Nothing showed on the micro:bit', 'Step 1', 'The cable was loose. We pushed it in and downloaded again.'],
    ['', '', ''],
    ['', '', ''],
], widths=[34, 26, 40], fills={(0, c): GRAY for c in range(3)})
g.question('Why does the checklist start with the cable instead of “try another micro:bit”?',
           'It starts with the cable because …')
g.steps([
    f'{cap(SHARE)}. Paste it in the table below.',
    f'Then {SCREENSHOT}. Click in the screenshot row below and {PASTE}.',
], start=13)
g.number('My first program.')
g.table(None, [
    ['<b>Share link</b>', ''],
    ['<b>Screenshot of my blocks</b>', ''],
], widths=[35, 65])
g.callout('DID YOU KNOW?', [
    'The micro:bit was designed by the BBC in the United Kingdom. In 2016, about a million were given free to 11- and 12-year-olds there. Millions of students around the world have used one since.'])

g.banner('Wrap Up')
g.question('How does a tiny computer show us something? Use the words <b>program</b>, <b>simulator</b> and <b>download</b> in your answer.',
           'First I build a program, which is … I test it in the simulator, which … Then I download it, which …', lines=3)

g.callout('BEFORE YOU FINISH', checklist=[
    'Warm-up: Question 1 is answered.',
    'Part 1: Question 2 has your prediction and what the simulator showed. Question 3 explains why the order changed.',
    'Part 2: Question 4 says whether the real micro:bit matched. Question 5 has at least one row. Question 6 is answered.',
    'Part 2: Question 7 has your share link and a screenshot of your blocks.',
    'Wrap Up: Question 8 uses program, simulator and download.'])

g.callout('DONE EARLY?', [
    'Move your show string block into the <b>forever</b> block. What happens now? Then add a second show icon inside forever, so it shows your name and two pictures over and over. Paste your new share link below and say what forever does.'])
g.response('My new link … Forever makes the micro:bit …')

g.build('g7-u1-l1')
