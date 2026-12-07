# Grade 8 · Unit 1 · Lesson 1: Hello, micro:bit. Build: python3 -I g8-u1-l1.py
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from guide import Guide

g = Guide('Hello, micro:bit', 8, 1, 'Code Studio', 1,
          'How does a micro:bit know which light to turn on?', 'blue', ai=True)

g.callout('HOW THIS WORKS', [
    'You and your partner work through this guide in order. Keep the <b>Lesson 1</b> page of cs.dmcsemail.org open in another tab. It has the links you need, and it tells you when to check your answers.',
    'Partner A reads each step out loud. Switch readers at the start of each Part. Your pair shares one micro:bit and a USB cable. You each build your own program on your own Chromebook and test it in the simulator, then take turns downloading it to your micro:bit. You each type your own answers in your own copy of this guide.',
    'Your teacher can see this guide while you work. It saves by itself, so there is nothing to turn in.',
    'Stuck? 1) Reread the step. 2) Ask your partner. 3) Ask the <b>Code Coach</b> Gem for a hint (link on the Lesson 1 page). 4) Raise your hand.'])

g.callout('📌 QUICK REVIEW — study this page for the quiz',
          big='Every LED has an address: (x, y).',
          lines=['What to know:'], bullets=[
    'The micro:bit has 25 <b>LEDs</b> in a 5 by 5 grid.',
    'Each LED has a <b>coordinate</b> (x, y). x counts across from 0 on the left to 4 on the right. y counts down from 0 at the top to 4 at the bottom. (0, 0) is the top-left corner.',
    'An <b>input</b> is information going into the device, like a button press. An <b>output</b> is what it does, like lighting LEDs.',
    'An <b>event</b> is something that happens, like “button A pressed.” Code inside an event block runs every time that event happens.'])

g.key_words([
    ('coordinate', 'A pair of numbers (x, y) that gives the position of one LED.', '(4, 0) is the top-right LED'),
    ('LED', 'A tiny light. The micro:bit has 25 of them.', 'plot x 2 y 2 turns on the center LED'),
    ('input', 'Information that goes into a device.', 'Pressing button A'),
    ('output', 'What a device does or shows.', 'A heart on the LEDs'),
    ('event', 'Something that happens that a program can respond to.', 'on button A pressed'),
])

g.banner('Warm-up — Millions of Lights')
g.question('A phone screen is made of millions of tiny lights. How could a computer tell exactly which one to turn on?',
           'It could…')

g.banner('Read This First — Addresses for Lights')
g.p('The micro:bit is a small computer with 25 LEDs, two buttons and several sensors. You program it in <b>MakeCode</b>, a free website. MakeCode shows a <b>simulator</b>, a picture of a micro:bit that runs your code right on the screen. Test there first, then <b>download</b> the program to your pair’s real micro:bit.')
g.p('Every LED has a coordinate. x goes across. y goes <b>down</b>, which is the opposite of a math graph. Both start at 0:')
grid = [[f'<b>y = {y}</b>'] + [f'({x}, {y})' for x in range(5)] for y in range(5)]
g.table(['', 'x = 0', 'x = 1', 'x = 2', 'x = 3', 'x = 4'], grid,
        fills={(r, 0): ('#1F2A44', '#FFFFFF') for r in range(5)}, size=10)
g.p('The block <b>plot x 2 y 2</b> turns on the center LED. <b>unplot</b> turns one off. An event block like <b>on button A pressed</b> holds code that runs only when that button is pressed.')
g.callout('THE BIG IDEA', big='A computer can’t point. It needs an exact address for everything.')

g.banner('Part 1 — Meet MakeCode')
g.steps([
    'Open a new tab and go to <b>makecode.microbit.org</b>. Click <b>Sign In</b> at the top right, choose <b>Clever</b> and log in with your school account. Then click <b>New Project</b>. Name it <b>L1 Hello</b> and your first name.',
    'Click <b>Basic</b> in the list of block categories. Drag a <b>show icon</b> block into the <b>on start</b> block. Click the green play arrow. Watch the simulator on the left: the heart appears.',
    'Delete the <b>forever</b> block for now: drag it back onto the categories list.',
    'Click <b>Led</b> (under Basic). Drag a <b>plot x 0 y 0</b> block under show icon. Leave it at x 0 and y 0 and watch the simulator. Then change it to x 4 and y 0. Where did the light move?'])
g.question('What did the simulator show after Step 2? Where did the light turn on in Step 4, where did it move, and why?',
           'After Step 2… At x 0, y 0 the light… At x 4, y 0 it moved… because…')
g.steps(['Connect your micro:bit: plug it into your Chromebook with the USB cable. Click the <b>…</b> next to <b>Download</b>, choose <b>Connect device</b> and follow the steps. You only do this once per Chromebook. Then click <b>Download</b> and watch the real micro:bit. Then your partner connects and downloads their program.'], start=5)
g.question('Did the real micro:bit match the simulator? If not, what was different?',
           'The real micro:bit…')

g.banner('Part 2 — Plot by Address')
g.steps([
    'Remove the show icon block so only plot blocks are in on start.',
    'Before you build anything, <b>predict</b>: if you plot (0, 0), (4, 0), (0, 4), (4, 4) and (2, 2), what shape will the LEDs make? Write it in the table.',
    'Add 4 more plot blocks so you have five, one for each point. Check the simulator.',
    'Now draw a smiley face using only plot blocks. Work out the coordinates first, then build it.',
    'Download your smiley to the micro:bit. Take turns: Partner A downloads, then Partner B.'])
g.number('Predict, then test.')
q3 = g.q
g.table(['', 'My answer'], [
    ['<b>My prediction for the five points</b>', ''],
    ['<b>What the simulator showed</b>', ''],
    ['<b>Coordinates I used for the smiley</b>', ''],
], widths=[40, 60])
g.callout('✅ CHECK YOUR ANSWER', [
    f'When Question {q3} is done (not before), open the Lesson 1 page and click <b>Check: Plot by Address</b>. Don’t erase your answer. If you missed something, add a note to Question {q3}.'])

g.p('Now practice reading addresses with AI. The <b>Code Coach</b> Gem is a version of Gemini your teacher set up for this unit. It gives hints and asks questions, but it won’t write your code for you. Open it from the link on the lesson page.')
g.steps([
    'Open the <b>Code Coach</b> Gem. Type: <i>Quiz me on micro:bit LED coordinates. Give me 5, one at a time, and tell me if I’m right.</i>',
    'Answer each one without looking at the grid in Read This First. Then ask it for one coordinate that tricked you, and why.'])
g.question('How many did you get right? Which one tricked you, and what did the Gem say about it?',
           'I got … out of 5. The tricky one was… The Gem said…', tag='gem')

g.banner('Part 3 — Buttons')
g.steps([
    'Click <b>Input</b> and drag out an <b>on button A pressed</b> block. Put a <b>show icon</b> block inside it and pick any icon.',
    'Drag out a second <b>on button pressed</b> block and change it to <b>B</b>. Inside it, draw your own picture with a <b>show leds</b> block (click the squares to turn them on).',
    'Test in the simulator: click the A and B buttons on the picture of the micro:bit.',
    'Download it to your micro:bit and press the real A and B buttons. Then let your partner download theirs.',
    'Click <b>Share</b> (top of the screen), then <b>Share Project</b>, and copy the link. Paste it under Question 6. Then take a screenshot of your blocks: press <b>Ctrl + Shift + Show windows</b> and drag a box around them. Click in the box and press <b>Ctrl + V</b>.'])
g.number('My button program.')
g.table(None, [
    ['<b>Share link</b>', ''],
    ['<b>Screenshot of my blocks</b>', ''],
    ['<b>What happened when I pressed the real buttons</b>', ''],
], widths=[35, 65])
g.callout('CHECK YOURSELF', checklist=[
    'Button A and button B show different pictures on the real micro:bit.',
    'Your share link opens your project (try it in a new tab).'])
g.callout('DID YOU KNOW?', [
    'The micro:bit was designed by the BBC in the United Kingdom. In 2016, about a million were given free to 11- and 12-year-olds across the UK. Millions of students around the world have used one since.'])

g.banner('Wrap Up')
g.question('In your button program, what is the input, what is the output and what is the event?',
           'The input is… The output is… The event is…', lines=3)

g.callout('BEFORE YOU FINISH', checklist=[
    'Warm-up: Question 1 is answered.',
    'Part 1: Question 2 explains what changed and why. Question 3 says whether the real micro:bit matched.',
    'Part 2: Question 4 has your prediction, the result and your smiley coordinates, and you opened the check. Question 5 has your Code Coach quiz score.',
    'Part 3: Question 6 has your share link, a screenshot and what happened on the real micro:bit.',
    'Wrap Up: Question 7 names an input, an output and an event.'])

g.callout('DONE EARLY?', [
    'Add an <b>on button A+B pressed</b> event that clears the screen, then plots a picture one LED at a time with a short <b>pause</b> between each plot. Paste your new share link below.'])
g.response('My A+B program link… What it does…')

g.build('g8-u1-l1')
