# Grade 8 · Unit 1 · Lesson 4: Make It Move. Build: python3 -I g8-u1-l4.py
# Rewritten 2026-12-10 in the "Keep it simple" style (model: g8-u1-l2.py): students have never coded before.
# One idea per Part: Part 1 = change a variable each frame, Part 2 = wrap with if x > 4, Part 3 = pause sets the speed.
# Master Doc: 1y2XNdiYkrIh6GyY2ueEO1H8o1BefdLdLm4AZ_RWF4CA (steps made into Docs checklists after upload). Edit that Doc in place.
# The second dot, bounce and the Gem moved to Done Early.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from guide import Guide, SHARE, SCREENSHOT, PASTE, cap

g = Guide('Make It Move', 8, 1, 'Code Studio', 4,
          'How do variables turn a picture into an animation?', 'blue', ai=True)

EX = ('#FFFFFF', '#8A8F99')  # gray "done for you" cells


def code(*lines):
    """A block program shown as indented text."""
    pad = lambda s: s.replace('  ', '&nbsp;&nbsp;&nbsp;&nbsp;')
    g.table(None, [['<span style="font-family:Courier New">' + '<br>'.join(pad(l) for l in lines) + '</span>']])


g.callout('HOW THIS WORKS', [
    'Work with your partner, in order. Keep the <b>Lesson 4</b> page of bro.dmcsemail.org open in another tab.',
    'Partner A reads out loud. Switch readers each Part. You each build on your own Chromebook and type in your own guide. You share one micro:bit.',
    'Stuck? Reread the step. Ask your partner. Ask the <b>Code Coach</b> Gem (link on the lesson page). Then raise your hand.'])

g.callout('📌 QUICK REVIEW — study this page for the quiz',
          big='Change a variable a little each frame, and the picture moves.',
          lines=['What to know:'], bullets=[
    'An <b>animation</b> is many pictures, called <b>frames</b>, shown fast, one after another.',
    'Each time through <b>forever</b> is one frame. <b>change x by 1</b> moves the dot one LED.',
    '<b>if x &gt; 4 then set x to 0</b> sends the dot back to the start. <b>&gt;</b> means “greater than.”'])

g.key_words([
    ('animation', 'Pictures shown fast, one after another, so something looks like it moves.', 'A dot sliding across the micro:bit'),
    ('frame', 'One picture in an animation.', 'Frame 3 shows the dot at (2, 2)'),
    ('forever', 'A loop that repeats the blocks inside it again and again, until you turn it off.', 'Each time through forever is one frame'),
    ('&gt; (greater than)', 'Asks if the first number is bigger than the second.', '5 &gt; 4 is true. 3 &gt; 4 is false.'),
])

g.banner('Warm-up — Flipbooks')
g.question('A flipbook is a stack of drawings. Each page is a little different from the one before. '
           'Why does the drawing look like it moves when you flip the pages fast?',
           'It looks like it moves because…')

g.banner('Read This First — Frames')
g.p('An <b>animation</b> is many pictures shown fast, one after another. Each picture is a <b>frame</b>.')
g.p('To make a dot move right: draw it, wait, erase it, then draw it one LED to the right. Do that again and again.')
g.p('A variable named <b>x</b> will hold the dot’s column. Here are the blocks you will use:')
g.table(['Block', 'What it does'], [
    ['<b>set x to 0</b>', 'Puts the number 0 in x.'],
    ['<b>change x by 1</b>', 'Adds 1 to x. If x was 2, now it is 3.'],
    ['<b>forever</b>', 'Repeats the blocks inside it, again and again.'],
    ['<b>clear screen</b>', 'Turns off every LED.'],
    ['<b>pause (ms) 200</b>', 'Waits 200 milliseconds. 1000 ms is 1 second, so 200 ms is 1/5 of a second.'],
], widths=[30, 70])
g.p('Here is the program:')
code('on start', '  set x to 0', '', 'forever', '  clear screen', '  plot x [x] y [2]', '  pause (ms) 200', '  change x by 1')
g.p('<b>on start</b> runs one time. Then <b>forever</b> runs again and again. Each time through forever is one frame.')
g.callout('WORKED EXAMPLE', [
    '<b>Frame 1:</b> x is 0. The dot lights at (0, 2). Then x changes to 1.',
    '<b>Frame 2:</b> x is 1. The dot lights at (1, 2). Then x changes to 2.',
    'Each frame, the dot moves one LED to the right.'])
g.callout('THE BIG IDEA', big='Change a variable a little each frame, and the picture moves.')

g.banner('Part 1 — Make the Dot Move')
g.number('Trace the program above. <b>Don’t build it yet.</b> What is x at the start of each frame? Which LED lights? Rows 1 and 2 are done for you.')
q2 = g.q
g.table(['Frame', 'x at the start of the frame', 'LED that lights'],
        [['1', '<i>0</i>', '<i>(0, 2)</i>'], ['2', '<i>1</i>', '<i>(1, 2)</i>']] + [[str(i), '', ''] for i in range(3, 8)],
        widths=[20, 40, 40], fills={(r, c): EX for r in range(2) for c in (1, 2)})
g.p('Hint: the LEDs only go from 0 to 4. What happens when x is 5?', italic=True, color='#4A4F5E')
g.callout('LOCK IN, THEN CHECK', [
    f'When Question {q2} is done, open the Lesson 4 page and click <b>Check: Frames</b>. Don’t change your answers.'])
g.p('Now build it.')
g.steps([
    'Go to <b>makecode.microbit.org</b>. Check that you’re signed in with Clever (top right).',
    'Click <b>New Project</b>. Name it <b>L4 Move</b>.',
    'Click <b>Variables</b>, then <b>Make a Variable</b>. Name it <b>x</b>.',
    'Drag <b>set x to 0</b> into <b>on start</b>.',
    'Click <b>Basic</b>, then <b>… more</b>. Drag <b>clear screen</b> into <b>forever</b>.',
    'Click <b>Led</b>. Drag <b>plot x [0] y [0]</b> under clear screen.',
    'Click <b>Variables</b>. Drag <b>x</b> onto the 0 after x.',
    'Click the 0 after y. Type <b>2</b>.',
    'Click <b>Basic</b>. Drag <b>pause (ms) 100</b> under the plot block.',
    'Click the 100. Type <b>200</b>.',
    'Click <b>Variables</b>. Drag <b>change x by 1</b> under the pause block.',
    'Watch the simulator. Then download it to your micro:bit.'])
g.question('What happened after the dot reached the right edge? Did it match frames 6 and 7 of your trace?',
           'After the right edge, the dot… It matched / didn’t match because…')

g.banner('Part 2 — Wrap Around')
g.p('The dot ran off the edge because x kept growing: 5, 6, 7… There are no LEDs there.')
g.p('To fix it, send x back to 0 when it gets too big. The sign <b>&gt;</b> means <b>greater than</b>. <b>x &gt; 4</b> asks: is x bigger than 4?')
g.p('Add an if block at the end of forever:')
code('forever', '  clear screen', '  plot x [x] y [2]', '  pause (ms) 200', '  change x by 1', '  if [x &gt; 4] then', '    set x to 0')
g.callout('WORKED EXAMPLE', [
    '<b>Frame 5:</b> x is 4. The dot lights at (4, 2). Then x changes to 5.',
    'Is 5 &gt; 4? True. So the if block sets x to 0.',
    '<b>Frame 6:</b> x is 0. The dot is back at (0, 2).'])
g.number('Trace frames 5 to 8 with the fix. Row 1 is done for you.')
q4 = g.q
g.table(['Frame', 'x at the start of the frame', 'LED that lights'],
        [['5', '<i>4</i>', '<i>(4, 2)</i>']] + [[str(i), '', ''] for i in range(6, 9)],
        widths=[20, 40, 40], fills={(0, 1): EX, (0, 2): EX})
g.callout('LOCK IN, THEN CHECK', [
    f'When Question {q4} is done, open the Lesson 4 page and click <b>Check: Wrap Around</b>. Don’t change your answers.'])
g.p('Now add the fix.')
g.steps([
    'Click <b>Logic</b>. Drag <b>if true then</b> under <b>change x by 1</b>, inside forever.',
    'Click <b>Logic</b>. Drag the <b>0 &lt; 0</b> block onto the word <b>true</b>.',
    'Click the <b>&lt;</b> sign. Pick <b>&gt;</b>.',
    'Click <b>Variables</b>. Drag <b>x</b> onto the first 0.',
    'Click the second 0. Type <b>4</b>. Your if block now says <b>if x &gt; 4 then</b>.',
    'Click <b>Variables</b>. Drag <b>set x to 0</b> inside the if block.',
    'Watch the simulator. Then download it to your micro:bit.',
    'Check your trace in Debug mode. Under the simulator, click the <b>bug button 🐞</b>.',
    'Keep clicking <b>Step</b>. Watch x in the <b>Variables</b> list. When x gets to 5, watch what the if block does.',
    'Click the bug button again to leave Debug mode.'])
g.question('Does the dot come back on the left of your real micro:bit? What did x do in Debug mode after it got to 5?',
           'The dot… In Debug mode, x…')

g.banner('Part 3 — Fast or Slow')
g.p('The pause sets the speed. A short pause makes fast frames. A long pause makes slow frames.')
g.steps([
    'Click the 200 in the pause block. Type <b>50</b>.',
    'Download it. Watch the real micro:bit.',
    'Change the pause to <b>500</b>.',
    'Download it. Watch the real micro:bit.',
    f'{cap(SHARE)}. Paste it under Question 6.',
    f'{cap(SCREENSHOT)}. Click in the screenshot row under Question 6 and {PASTE}.'])
g.number('My speed test.')
g.table(['pause (ms)', 'How the dot moved'], [['50', ''], ['200', ''], ['500', '']], widths=[25, 75])
g.table(None, [
    ['<b>Share link</b>', ''],
    ['<b>Screenshot of my blocks</b>', ''],
], widths=[35, 65])
g.callout('CHECK YOURSELF', checklist=[
    'The dot moves across the middle row of your real micro:bit.',
    'When it reaches the right edge, it comes back on the left.'])
g.callout('DID YOU KNOW?', [
    'Movies show 24 frames every second. Most video games try for 60. Your animation with pause 200 shows 5 frames a second. That’s why the dot hops instead of glides.'])

g.banner('Wrap Up')
g.question('Explain how your program makes the dot move. Use the words variable and frame.',
           'Each frame… The variable x…', lines=3)

g.callout('BEFORE YOU FINISH', checklist=[
    'Warm-up: Question 1 is answered.',
    'Part 1: Question 2 has x and the LED for all 7 frames, and you opened the check. Question 3 says what happened at the edge.',
    'Part 2: Question 4 has your trace, and you opened the check. Question 5 says what happened on the micro:bit and in Debug mode.',
    'Part 3: Question 6 has your speed test, your share link and your screenshot.',
    'Wrap Up: Question 7 uses the words variable and frame.'])

g.callout('DONE EARLY?', [
    'Pick one. Write what you did below.',
    '<b>A.</b> Add a second dot that moves <b>down</b> column 2. Make a variable <b>y</b>. Plot <b>x [2] y [y]</b>, change y by 1, and make y wrap too.',
    '<b>B.</b> Make the dot <b>bounce</b> instead of wrap. Make a variable <b>step</b> set to 1, and use <b>change x by step</b>. When x reaches 4, set step to -1. When x reaches 0, set step to 1.',
    '<b>C.</b> Open the <b>Code Coach</b> Gem. Type: <i>Give me 3 short micro:bit programs where a variable changes in a loop. Ask me what the variable equals at the end. One at a time, and tell me if I’m right.</i>'])
g.response('I picked… What happened…')

g.build('g8-u1-l4')
