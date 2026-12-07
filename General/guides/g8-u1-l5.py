# Grade 8 · Unit 1 · Lesson 5: Buttons and Choices. Build: python3 -I g8-u1-l5.py
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from guide import Guide, SHARE, SCREENSHOT, PASTE, cap

g = Guide('Buttons and Choices', 8, 1, 'Code Studio', 5,
          'How can a program react to what the user does?', 'blue', ai=True)

g.callout('HOW THIS WORKS', [
    'You and your partner work through this guide in order. Keep the <b>Lesson 5</b> page of cs.dmcsemail.org open in another tab. It has the links you need, and it tells you when to check your answers.',
    'Partner A reads each step out loud. Switch readers at the start of each Part. Your pair shares one micro:bit and a USB cable. You each build your own program on your own Chromebook and test it in the simulator, then take turns downloading it to your micro:bit. You each type your own answers in your own copy of this guide.',
    'Your teacher can see this guide while you work. It saves by itself, so there is nothing to turn in.',
    'Stuck? 1) Reread the step. 2) Ask your partner. 3) Ask the <b>Code Coach</b> Gem for a hint (link on the Lesson 5 page). 4) Raise your hand.'])

g.callout('📌 QUICK REVIEW — study this page for the quiz',
          big='Events change the state. The forever loop shows whatever the state says.',
          lines=['What to know:'], bullets=[
    'An <b>event handler</b> is a block like <b>on button A pressed</b> or <b>on shake</b>. The blocks inside it run every time that event happens.',
    'The program’s <b>state</b> is what it remembers right now, stored in a variable. A variable named <b>mode</b> can remember which picture to show.',
    '<b>if/else</b> runs one set of blocks when the condition is true and the other set when it is false: <b>if mode = 0 then show heart, else show smiley</b>.',
    'A <b>sensor</b> measures something in the world. The micro:bit’s accelerometer is the sensor that feels a shake or a tilt.'])

g.key_words([
    ('event handler', 'Blocks that run when an event happens.', 'on button A pressed → set mode to 0'),
    ('if/else', 'Runs one set of blocks if a condition is true, and the other set if it is false.', 'if mode = 0 show heart, else show smiley'),
    ('state', 'What a program remembers right now, stored in a variable.', 'mode is 1, so the smiley shows'),
    ('sensor', 'A part that measures something in the world.', 'The accelerometer feels a shake'),
])

g.banner('Warm-up — Remember My Choice')
g.question('A TV remembers which channel you picked, even after you put the remote down. Name another device that remembers a choice you made with a button. What does it remember?',
           'The … remembers…')

g.banner('Read This First — Events and State')
g.p('In Lesson 1, each button showed its own picture. That works for two pictures, but it gets messy once buttons have to change an animation that is already running. Programmers split the job in two:')
g.table(['Part of the program', 'Its job', 'Example'], [
    ['<b>Event handlers</b>', 'Change the state when something happens.', 'on button B pressed → set mode to 1'],
    ['<b>The forever loop</b>', 'Look at the state and show the right thing.', 'if mode = 0 show heart, else show smiley'],
], widths=[25, 40, 35])
g.p('The variable <b>mode</b> holds the program’s <b>state</b>. Pressing a button doesn’t draw anything by itself. It changes mode, and the forever loop does the rest.')
g.callout('THE BIG IDEA', big='Events change the state. The forever loop shows whatever the state says.')

g.banner('Part 1 — Predict the State')
g.p('Here is the program you will build:')
g.table(None, [['<span style="font-family:Courier New">on start: set mode to 0<br>on button A pressed: set mode to 0<br>on button B pressed: set mode to 1<br><br>forever<br>&nbsp;&nbsp;&nbsp;&nbsp;if mode = 0 then show icon heart<br>&nbsp;&nbsp;&nbsp;&nbsp;else show icon smiley</span>']])
g.number('Fill in mode and the picture after each thing that happens.')
q2 = g.q
g.table(['What happens', 'mode', 'Picture on the micro:bit'], [
    ['The program starts', '', ''], ['Press B', '', ''], ['Press B again', '', ''], ['Press A', '', ''], ['Press B', '', ''],
], widths=[40, 20, 40])
g.callout('LOCK IN, THEN CHECK', [
    f'Agree with your partner on Question {q2}, then open the Lesson 5 page and click <b>Check: Mode Trace</b>. Don’t change your answers.'])

g.banner('Part 2 — Build It')
g.steps([
    'Go to <b>makecode.microbit.org</b> (check that you’re signed in with Clever, top right) and start a <b>New Project</b> named <b>L5 Choices</b>.',
    'Make a variable named <b>mode</b>. Put <b>set mode to 0</b> in <b>on start</b>.',
    'From <b>Input</b>, drag out <b>on button A pressed</b> and <b>on button B pressed</b>. Put <b>set mode to 0</b> in A and <b>set mode to 1</b> in B.',
    'From <b>Logic</b>, drag the <b>if true then … else</b> block into <b>forever</b>. Make the condition <b>mode = 0</b>, put <b>show icon</b> heart in the top part and <b>show icon</b> smiley in the else part.',
    'Test it in the simulator, then download it and press the real buttons in the same order as Question ' + str(q2) + '.'])
g.number('Did the real micro:bit match your prediction? If not, which step was different, and why?')
g.response('It matched / didn’t match because…')
q3 = g.q

g.banner('Part 3 — Change an Animation While It Runs')
g.p('Now use events to control your moving dot from Lesson 4. The buttons change the speed, and a shake restarts it. Shaking is noticed by a <b>sensor</b>, the accelerometer.')
g.steps([
    'Start a <b>New Project</b> named <b>L5 Speed</b>. Rebuild your Lesson 4 moving dot with wrap-around (open your L4 Move project in another tab to look at it).',
    'Make a variable named <b>speed</b>. In on start, <b>set speed to 200</b>. Drag the round <b>speed</b> block into the pause block so it says <b>pause (ms) speed</b>.',
    'Add <b>on button A pressed → set speed to 500</b> (slow) and <b>on button B pressed → set speed to 50</b> (fast).',
    'From <b>Input</b>, add <b>on shake → set x to 0</b>. Shake the real micro:bit (gently!) and watch the dot jump back to the start.',
    f'Download it and test every event on the real micro:bit. Then {SHARE}. Then {SCREENSHOT}. Paste the link and the screenshot in the rows under Question 4 ({PASTE}).'])
g.number('Test every event.')
q4 = g.q
g.table(['Event', 'What the state variable became', 'What I saw on the micro:bit'], [
    ['Press A', '', ''], ['Press B', '', ''], ['Shake', '', ''],
], widths=[20, 40, 40])
g.table(None, [
    ['<b>Share link</b>', ''],
    ['<b>Screenshot of my blocks</b>', ''],
], widths=[35, 65])
g.callout('✅ CHECK YOUR ANSWERS', [
    f'When Question {q4} is done, open the Lesson 5 page and click <b>Check: Speed Controls</b>.'])
g.callout('DID YOU KNOW?', [
    'Your phone has an accelerometer like the micro:bit’s. It’s how the screen knows to turn sideways when you turn the phone, and how a fitness app counts your steps.'])

g.p('Quiz yourself with the <b>Code Coach</b> Gem, the version of Gemini your teacher set up for this unit. Open it from the link on the lesson page.')
g.steps([
    'Type: <i>Quiz me with 3 questions about a micro:bit program where button events change a variable called mode, and an if/else shows a picture. One at a time, and tell me if I’m right.</i>',
    'Answer each one on your own before you send it.'])
g.question('How many did you get right? Which question was hardest, and what did the Gem say?',
           'I got … out of 3. The hardest one was… The Gem said…', tag='gem')

g.callout('HEADS UP', [
    '<b>Quiz 1</b> is next class. It covers Lessons 1 to 5: coordinates, loops and nested loops, conditions, variables and animation, and events. Study the Quick Review and Key Words in each guide, or open the <b>Unit 1 study guide</b> on the website.'])

g.banner('Wrap Up')
g.question('Explain state using your Part 3 program. What does the speed variable remember, what changes it, and how does the forever loop use it?',
           'The speed variable remembers… It changes when… The forever loop…', lines=3)

g.callout('BEFORE YOU FINISH', checklist=[
    'Warm-up: Question 1 is answered.',
    f'Part 1: Question {q2} has mode and the picture for every row, and you opened the check.',
    f'Part 2: Question {q3} says whether the real micro:bit matched.',
    f'Part 3: Question {q4} has all three events, your share link and a screenshot, and you opened the check. Question {q4 + 1} has your Code Coach quiz.',
    f'Wrap Up: Question {q4 + 2} explains what the variable remembers and what changes it.'])

g.callout('DONE EARLY?', [
    'Add a third picture to Part 2. Make <b>on shake</b> set mode to 2. Then click the <b>+</b> on the if block to add an <b>else if</b>: if mode = 0 show a heart, else if mode = 1 show a smiley, else show a picture of your own.'])
g.response('My three-picture share link…')

g.build('g8-u1-l5')
