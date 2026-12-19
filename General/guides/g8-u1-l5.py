# Grade 8 · Unit 1 · Lesson 5: Buttons and Choices. Build: python3 -I g8-u1-l5.py
# Rewritten 2026-12-10 in the "Keep it simple" style (model: g8-u1-l2.py): students have never coded before.
# One idea per Part: Part 1 = buttons change a state variable and if/else shows it, Part 2 = buttons change the
# Master Doc: 1I04zeGH4TA59-38A3AaYlLU9N5suZAUm-T5LJXpiIek (steps made into Docs checklists after upload). Edit that Doc in place.
# speed of the Lesson 4 dot. Shake (sensor), else if and the Gem moved to Done Early.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from guide import Guide, SHARE, SCREENSHOT, PASTE, cap

g = Guide('Buttons and Choices', 8, 1, 'Code Studio', 5,
          'How can a program react to what the user does?', 'blue', ai=True)

EX = ('#FFFFFF', '#8A8F99')  # gray "done for you" cells


def code(*lines):
    """A block program shown as indented text."""
    pad = lambda s: s.replace('  ', '&nbsp;&nbsp;&nbsp;&nbsp;')
    g.table(None, [['<span style="font-family:Courier New">' + '<br>'.join(pad(l) for l in lines) + '</span>']])


g.callout('HOW THIS WORKS', [
    'Work with your partner, in order. Keep the <b>Lesson 5</b> page of bro.dmcsemail.org open in another tab.',
    'Partner A reads out loud. Switch readers each Part. You each build on your own Chromebook and type in your own guide. You share one micro:bit.',
    'Stuck? Reread the step. Ask your partner. Ask the <b>Code Coach</b> Gem (link on the lesson page). Then raise your hand.'])

g.callout('📌 QUICK REVIEW — study this page for the quiz',
          big='Buttons change the state. The forever loop shows what the state says.',
          lines=['What to know:'], bullets=[
    'A program’s <b>state</b> is what it remembers right now. A variable holds it, like <b>mode</b>.',
    'An <b>event</b> block, like <b>on button A pressed</b>, runs when the button is pressed. Here it only changes the variable.',
    'An <b>if/else</b> block runs the top part when the condition is true. It runs the <b>else</b> part when it is false.'])

g.key_words([
    ('state', 'What a program remembers right now, kept in a variable.', 'mode is 1, so the smiley shows'),
    ('event', 'Something that happens that a program can respond to.', 'on button B pressed'),
    ('if/else', 'Runs the top part if the condition is true. Runs the else part if it is false.', 'if mode = 0 show a heart, else show a smiley'),
])

g.banner('Warm-up — Remember My Choice')
g.question('A TV remembers which channel you picked. You press a button once, and it stays on that channel. '
           'Name another device that remembers a choice you made with a button. What does it remember?',
           'The … remembers…')

g.banner('Read This First — Remember a Choice')
g.p('In Lesson 1, pressing a button showed a picture right away. Now a button will change a <b>variable</b> instead. The variable remembers your choice.')
g.p('What a program remembers right now is called its <b>state</b>. Here, a variable named <b>mode</b> holds the state. mode is 0 or 1.')
g.p('In Lesson 3 you used an if block. An <b>if/else</b> block has two parts. If the condition is true, the top part runs. If it is false, the <b>else</b> part runs. <b>else</b> means “otherwise.”')
g.p('Here is the program:')
code('on start', '  set mode to 0', '',
     'on button A pressed', '  set mode to 0', '',
     'on button B pressed', '  set mode to 1', '',
     'forever', '  if [mode = 0] then', '    show icon (heart)', '  else', '    show icon (smiley)')
g.p('The buttons don’t draw anything. They only change mode. The forever loop checks mode again and again and shows the right picture.')
g.callout('WORKED EXAMPLE', [
    '<b>The program starts.</b> on start sets mode to 0. Is mode = 0? True. The heart shows.',
    '<b>Press B.</b> mode becomes 1. Is mode = 0? False. The else part runs. The smiley shows.'])
g.callout('THE BIG IDEA', big='Buttons change the state. The forever loop shows what the state says.')

g.banner('Part 1 — Remember a Choice')
g.number('Trace the program. <b>Don’t build it yet.</b> Fill in mode and the picture after each thing that happens. Row 1 is done for you.')
q2 = g.q
g.table(['What happens', 'mode', 'Picture'],
        [['The program starts', '<i>0</i>', '<i>heart</i>'], ['Press B', '', ''], ['Press B again', '', ''], ['Press A', '', ''], ['Press B', '', '']],
        widths=[40, 20, 40], fills={(0, 1): EX, (0, 2): EX})
g.p('Hint: if mode is already 1, what does pressing B do?', italic=True, color='#4A4F5E')
g.callout('LOCK IN, THEN CHECK', [
    f'When Question {q2} is done, open the Lesson 5 page and click <b>Check: Mode Trace</b>. Don’t change your answers.'])
g.p('Now build it.')
g.steps([
    'Go to <b>makecode.microbit.org</b>. Check that you’re signed in with Clever (top right).',
    'Click <b>New Project</b>. Name it <b>L5 Choices</b>.',
    'Click <b>Variables</b>, then <b>Make a Variable</b>. Name it <b>mode</b>.',
    'Drag <b>set mode to 0</b> into <b>on start</b>.',
    'Click <b>Input</b>. Drag <b>on button A pressed</b> onto an empty spot.',
    'Click <b>Variables</b>. Drag <b>set mode to 0</b> into on button A pressed.',
    'Click <b>Input</b>. Drag another <b>on button A pressed</b> onto an empty spot. It looks gray for now. That’s OK.',
    'Click the <b>A</b> on the new block. Pick <b>B</b>.',
    'Click <b>Variables</b>. Drag <b>set mode to 0</b> into on button B pressed.',
    'Click the 0 in that block. Type <b>1</b>.',
    'Click <b>Logic</b>. Drag <b>if true then … else</b> into <b>forever</b>.',
    'Click <b>Logic</b>. Drag the <b>0 = 0</b> block onto the word <b>true</b>.',
    'Click <b>Variables</b>. Drag <b>mode</b> onto the first 0. Your block now says <b>if mode = 0 then</b>.',
    'Click <b>Basic</b>. Drag <b>show icon</b> into the top part of the if block. Leave it on the heart.',
    'Click <b>Basic</b>. Drag another <b>show icon</b> into the <b>else</b> part.',
    'Click the heart in the else part. Pick the <b>smiley face</b>.',
    'In the simulator, click <b>B</b>. Then click <b>A</b>. Watch the picture change.',
    'Download it to your micro:bit. Press the real buttons in the same order as Question 2.'])
g.question('Did the real micro:bit match your trace in Question 2? If not, which row was different?',
           'It matched / didn’t match. The row that was different…')

g.banner('Part 2 — Control the Speed')
g.p('A state can remember more than a picture. It can remember a speed.')
g.p('Your Lesson 4 dot uses <b>pause (ms) 200</b>. Put a variable named <b>speed</b> in the pause instead. Then the buttons can change how fast the dot moves:')
code('on start', '  set x to 0', '  set speed to 200', '',
     'on button A pressed', '  set speed to 500', '',
     'on button B pressed', '  set speed to 50', '',
     'forever', '  (your Lesson 4 blocks, with pause (ms) [speed])')
g.callout('WORKED EXAMPLE', [
    'Press A. speed becomes 500. Now every pause is 500 ms. The dot slows down.'])
g.steps([
    'Click <b>Home</b> (top left of MakeCode). Under <b>My Projects</b>, open <b>L4 Move</b>.',
    'Click <b>Variables</b>, then <b>Make a Variable</b>. Name it <b>speed</b>.',
    'Drag a <b>set … to 0</b> block into <b>on start</b>, under set x to 0.',
    'If the new block says <b>x</b>, click x and pick <b>speed</b>.',
    'Click the 0. Type <b>200</b>.',
    'Drag the round <b>speed</b> block onto the number in the pause block.',
    'Click <b>Input</b>. Drag <b>on button A pressed</b> onto an empty spot.',
    'Click <b>Variables</b>. Drag a <b>set … to 0</b> block into on button A pressed.',
    'If it says <b>x</b>, click x and pick <b>speed</b>.',
    'Click the 0. Type <b>500</b>.',
    'Click <b>Input</b>. Drag another <b>on button A pressed</b> onto an empty spot.',
    'Click the <b>A</b> on the new block. Pick <b>B</b>.',
    'Click <b>Variables</b>. Drag a <b>set … to 0</b> block into on button B pressed.',
    'If it says <b>x</b>, click x and pick <b>speed</b>.',
    'Click the 0. Type <b>50</b>.',
    'Download it to your micro:bit. Press A, then B. Watch the dot.',
    f'{cap(SHARE)}. Paste it under Question 4.',
    f'{cap(SCREENSHOT)}. Click in the screenshot row under Question 4 and {PASTE}.'])
g.number('Test each button.')
q4 = g.q
g.table(['Event', 'speed becomes', 'What I saw on the micro:bit'],
        [['The program starts', '<i>200</i>', '<i>The dot moves at the Lesson 4 speed.</i>'], ['Press A', '', ''], ['Press B', '', '']],
        widths=[25, 25, 50], fills={(0, 1): EX, (0, 2): EX})
g.table(None, [
    ['<b>Share link</b>', ''],
    ['<b>Screenshot of my blocks</b>', ''],
], widths=[35, 65])
g.callout('✅ CHECK YOUR ANSWERS', [
    f'When Question {q4} is done, open the Lesson 5 page and click <b>Check: Speed Controls</b>.'])
g.callout('CHECK YOURSELF', checklist=[
    'Pressing A slows the dot down on your real micro:bit.',
    'Pressing B speeds it up.'])
g.callout('DID YOU KNOW?', [
    'A video game works the same way. The controller buttons change variables, like your speed or which way you face. The game loop draws whatever those variables say, many times a second.'])

g.callout('HEADS UP', [
    '<b>Quiz 1</b> is next class. It covers Lessons 1 to 5: coordinates, loops, conditions, animation and button events. Study the Quick Review and Key Words in each guide, or open the <b>Unit 1 study guide</b> on the website.'])

g.banner('Wrap Up')
g.question('Explain state using your Part 2 program. What does the speed variable remember? What changes it? How does the forever loop use it?',
           'The speed variable remembers… It changes when… The forever loop…', lines=3)

g.callout('BEFORE YOU FINISH', checklist=[
    'Warm-up: Question 1 is answered.',
    'Part 1: Question 2 has mode and the picture for every row, and you opened the check. Question 3 says if the real micro:bit matched.',
    'Part 2: Question 4 has what each button did, your share link and your screenshot, and you opened the check.',
    'Wrap Up: Question 5 explains what speed remembers, what changes it and how forever uses it.'])

g.callout('DONE EARLY?', [
    'Pick one. Write what you did below.',
    '<b>A.</b> Shake to restart. From <b>Input</b>, add <b>on shake</b>. Put <b>set x to 0</b> inside it. Shake the micro:bit gently. A part inside it called a <b>sensor</b> feels the shake.',
    '<b>B.</b> Add a third picture to your L5 Choices program. Make <b>on button A+B pressed</b> set mode to 2. Click the <b>+</b> at the bottom of the if block. It adds an <b>else if</b>. Make it: if mode = 0 show a heart, else if mode = 1 show a smiley, else show a picture you pick.',
    '<b>C.</b> Open the <b>Code Coach</b> Gem. Type: <i>Quiz me with 3 questions about a micro:bit program where buttons change a variable called mode, and an if/else shows a picture. One at a time, and tell me if I’m right.</i>'])
g.response('I picked… What happened…')

g.build('g8-u1-l5')
