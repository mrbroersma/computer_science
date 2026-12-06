# Grade 8 · Unit 1 · Lesson 4: Make It Move. Build: python3 -I g8-u1-l4.py
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from guide import Guide

g = Guide('Make It Move', 8, 1, 'Code Studio', 4,
          'How do variables turn a picture into an animation?', 'blue', ai=True)

g.callout('HOW THIS WORKS', [
    'You and your partner work through this guide in order. Keep the <b>Lesson 4</b> page of cs.dmcsemail.org open in another tab. It has the links you need, and it tells you when to check your answers.',
    'Partner A reads each step out loud. Switch readers at the start of each Part. Your pair shares one micro:bit and a USB cable. You each build your own program on your own Chromebook and test it in the simulator, then take turns downloading it to your micro:bit. You each type your own answers in your own copy of this guide.',
    'Your teacher can see this guide while you work. It saves by itself, so there is nothing to turn in.',
    'Stuck? 1) Reread the step. 2) Ask your partner. 3) Ask the <b>Code Coach</b> Gem for a hint (link on the Lesson 4 page). 4) Raise your hand.'])

g.callout('📌 QUICK REVIEW — study this page for the quiz',
          big='An animation is frames shown one after another. A variable remembers where the picture is.',
          lines=['What to know:'], bullets=[
    'A <b>variable</b> is a named place to store a value that can change. <b>set x to 0</b> gives it a value. <b>change x by 1</b> adds 1 to it.',
    'An <b>animation</b> is a set of pictures called <b>frames</b>, shown one after another. Clear the screen, draw the dot at x, change x, and the dot moves.',
    '<b>pause</b> waits before the next frame. A short pause is a fast animation. A long pause is a slow one.',
    'The grid only goes from 0 to 4. To make the dot <b>wrap</b> back to the left edge, use <b>if x &gt; 4 then set x to 0</b>.'])

g.key_words([
    ('variable', 'A named place to store a value that can change.', 'x starts at 0 and goes up by 1 each frame'),
    ('animation', 'Pictures shown one after another so something looks like it’s moving.', 'A dot sliding across the micro:bit'),
    ('frame', 'One picture in an animation.', 'Frame 3 shows the dot at (2, 2)'),
    ('pause', 'Waits a number of milliseconds before the next block runs.', 'pause 200 waits one fifth of a second'),
])

g.banner('Warm-up — Flipbooks')
g.question('A flipbook is a stack of drawings. When you flip the pages fast, the drawing looks like it moves. Why does it look like motion, when every page is a still picture?',
           'It looks like it moves because…')

g.banner('Read This First — Frames and Variables')
g.p('To make a dot slide across the micro:bit, draw it in one spot, wait, erase it, and draw it one column to the right. Each picture is a <b>frame</b>.')
g.p('Instead of writing a plot block for every frame, keep the dot’s column in a <b>variable</b> named <b>x</b>. One plot block, <b>plot x x y 2</b>, draws the dot wherever x says. Then <b>change x by 1</b> moves it for the next frame. A <b>forever</b> loop repeats it:')
g.table(None, [['<span style="font-family:Courier New">on start<br>&nbsp;&nbsp;&nbsp;&nbsp;set x to 0<br><br>forever<br>&nbsp;&nbsp;&nbsp;&nbsp;clear screen<br>&nbsp;&nbsp;&nbsp;&nbsp;plot x x y 2<br>&nbsp;&nbsp;&nbsp;&nbsp;pause 200<br>&nbsp;&nbsp;&nbsp;&nbsp;change x by 1</span>']])
g.p('Each time through the forever loop is one frame: frame 1 draws the dot at (0, 2), frame 2 at (1, 2), and so on.')
g.callout('THE BIG IDEA', big='Change a variable a little each frame, and the picture moves.')

g.banner('Part 1 — Predict the Frames')
g.number('Don’t build anything yet. Trace the program above. What is x in each frame, and which LED lights?')
q2 = g.q
g.table(['Frame', 'x at the start of the frame', 'LED that lights'], [[str(i), '', ''] for i in range(1, 8)], widths=[20, 40, 40])
g.callout('LOCK IN, THEN CHECK', [
    f'Agree with your partner on Question {q2}, then open the Lesson 4 page and click <b>Check: Frames</b>. Don’t change your answers. Look closely at frames 6 and 7.'])

g.banner('Part 2 — Make It Move')
g.steps([
    'Go to <b>makecode.microbit.org</b> (check that you’re signed in with Clever, top right) and start a <b>New Project</b> named <b>L4 Move</b>.',
    'Click <b>Variables → Make a Variable</b> and name it <b>x</b>. Drag <b>set x to 0</b> into <b>on start</b>.',
    'Build the forever loop from Read This First. <b>clear screen</b> and <b>pause (ms)</b> are in <b>Basic</b>. <b>plot</b> is in <b>Led</b>. <b>change x by 1</b> is in <b>Variables</b>. Drag the round <b>x</b> block into the x slot of plot.',
    'Run it in the simulator and watch what happens after the dot reaches the right edge.',
    'Fix it so the dot <b>wraps</b> back to the left. From <b>Logic</b>, add an <b>if true then</b> block at the end of the forever loop. Use the comparison block <b>0 &lt; 0</b> (change it to <b>&gt;</b>) to make the condition <b>x &gt; 4</b>, and put <b>set x to 0</b> inside the if.',
    'Download it to your micro:bit and watch it run. Then let your partner download theirs.'])
g.number('What happened?')
q3 = g.q
g.table(None, [
    ['<b>Before the fix: what happened after the dot reached x = 4?</b>', ''],
    ['<b>Why did that happen?</b>', ''],
    ['<b>After the fix: what did the dot do on the real micro:bit?</b>', ''],
], widths=[45, 55])
g.callout('✅ CHECK YOUR ANSWER', [
    f'When Question {q3} is done, open the Lesson 4 page and click <b>Check: Wrap Around</b>.'])

g.banner('Part 3 — Speed and Direction')
g.steps([
    'Change the pause to <b>50</b>, then to <b>500</b>. Download each one and watch the real micro:bit.',
    'Now make a second dot that moves <b>down</b> column 2 at the same time. Make a new variable <b>y</b>, set it to 0 in on start, plot <b>x 2 y y</b> in the forever loop, change y by 1, and make y wrap too.',
    'Download it, then click <b>Share → Share Project</b> and copy the link. Take a screenshot of your blocks (<b>Ctrl + Shift + Show windows</b>), click in the box and press <b>Ctrl + V</b>.'])
g.number('Speed test.')
g.table(['pause (ms)', 'How the animation looked'], [['50', ''], ['200', ''], ['500', '']], widths=[25, 75])
g.number('My two-dot animation.')
q5 = g.q
g.table(None, [
    ['<b>Share link</b>', ''],
    ['<b>Screenshot of my blocks</b>', ''],
    ['<b>Where the two dots meet, and why</b>', ''],
], widths=[35, 65])
g.callout('CHECK YOURSELF', checklist=[
    'One dot moves across row 2 and one moves down column 2 on your real micro:bit.',
    'Both dots wrap back to the start instead of disappearing.'])
g.callout('DID YOU KNOW?', [
    'Movies show 24 frames every second. Most video games try for 60. Your micro:bit animation with pause 200 shows 5 frames a second, which is why it looks like the dot hops instead of glides.'])

g.p('Practice tracing variables with the <b>Code Coach</b> Gem, the version of Gemini your teacher set up for this unit. It gives hints and asks questions, but it won’t write your code for you. Open it from the link on the lesson page.')
g.steps([
    'Type: <i>Give me 3 short micro:bit programs where a variable changes in a loop. For each one, ask me what the variable equals at the end. One at a time, and tell me if I’m right.</i>',
    'Answer each one on your own before you send it.'])
g.question('How many did you get right? Write one of the programs it gave you and explain your answer.',
           'I got … out of 3. One program was… The variable ended at … because…', lines=3, tag='gem')

g.banner('Wrap Up')
g.question('Explain how your program makes the dot move. Use the words variable, frame and pause.',
           'Each frame… The variable x… The pause…', lines=3)

g.callout('BEFORE YOU FINISH', checklist=[
    'Warm-up: Question 1 is answered.',
    f'Part 1: Question {q2} has x and the LED for all 7 frames, and you opened the check.',
    f'Part 2: Question {q3} explains what happened before and after the fix, and you opened the check.',
    f'Part 3: Questions {q5 - 1} and {q5} have your speed test, share link and screenshot. Question {q5 + 1} has your Code Coach practice.',
    f'Wrap Up: Question {q5 + 2} uses the words variable, frame and pause.'])

g.callout('DONE EARLY?', [
    'Make the dot <b>bounce</b> instead of wrap. Make a variable <b>step</b> set to 1, and use <b>change x by step</b>. When x reaches 4, set step to -1. When x reaches 0, set step to 1.'])
g.response('My bounce share link… How it works…')

g.build('g8-u1-l4')
