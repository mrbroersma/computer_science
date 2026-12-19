# Grade 8 · Unit 1 · Lesson 13: Same Program, Typed Code. Build: python3 -I g8-u1-l13.py
# Built 2026-12-19 with the new Grade 8 rules (8th_CS/Planning/g8-guide-writing.md).
# Part 1 = open L4 Move, switch to JavaScript, match blocks to lines. Part 2 = type two changes, watch the blocks
# change, then make (and fix) a typo on purpose. A first look only: CFDA (high school) teaches typed code in Python.
# Quiz 3 is next class.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from guide import Guide, SHARE, SCREENSHOT, PASTE, BLOCKS, cap

g = Guide('Same Program, Typed Code', 8, 1, 'Code Studio', 13,
          'What changes, and what stays the same, when blocks become text?', 'blue', ai=True)

EX = ('#FFFFFF', '#8A8F99')  # gray "done for you" cells
MONO = 'font-family:Courier New;font-size:10pt'


def js(*lines):
    """Typed code shown line by line, keeping its spaces."""
    return f'<span style="{MONO}">' + '<br>'.join(l.replace(' ', '&nbsp;') for l in lines) + '</span>'


MOVE = ['let x = 0', 'basic.forever(function () {', '    basic.clearScreen()', '    led.plot(x, 2)',
        '    basic.pause(200)', '    x += 1', '    if (x > 4) {', '        x = 0', '    }', '})']

g.callout('TODAY YOU WILL', bullets=[
    'See a program you already built as typed code.',
    'Match each block to its line of JavaScript.',
    'Change the program by typing, and watch the blocks change too.'])

g.callout('HOW THIS WORKS', [
    'Work with your partner, in order. Keep the <b>Lesson 13</b> page of bro.dmcsemail.org open in another tab.',
    'You have two jobs. The <b>Builder</b> places the blocks on their Chromebook. The <b>Reader</b> reads each step out loud and checks every block against the picture. Switch jobs at Part 2. You share one micro:bit, and each of you types your own answers in your own guide.',
    'Stuck? First try the <b>If it didn’t work</b> box. Then ask your partner, then the <b>Code Coach</b> Gem (link on the lesson page). Then raise your hand.'])

g.callout('📌 QUICK REVIEW — study this page for the quiz',
          big='Blocks and typed code are two ways to write the same program.',
          lines=['What to know:'], bullets=[
    'MakeCode can show any program as <b>typed code</b> in a language called <b>JavaScript</b>. Each block becomes a line (or a few lines).',
    'The ideas stay the same: loops, ifs, variables and functions. Only the way you write them changes.',
    '<b>Syntax</b> is the spelling and punctuation rules of typed code. One missing <b>)</b> or a wrong capital letter, and the program won’t run.'])

g.key_words([
    ('JavaScript', 'A typed programming language. MakeCode can show your blocks in it.', 'led.plot(x, 2)'),
    ('typed code', 'A program written as text instead of blocks.', 'basic.pause(200)'),
    ('syntax', 'The spelling and punctuation rules of typed code.', 'Every ( needs a matching )'),
])

g.banner('Warm-up — Two Ways to Say It')
g.question('The same story can be told in English or in Spanish. What stays the same when you switch languages, and what changes?',
           'What stays the same is… What changes is…')

g.banner('Read This First — Blocks Become Text')
g.p('Since Lesson 1, you’ve written code by dragging blocks. Most programmers <b>type</b> their code instead. '
    'MakeCode can show the same program either way. At the top of the screen there is a switch: <b>Blocks</b> and <b>JavaScript</b>.')
g.p('<b>JavaScript</b> is a typed programming language. Here is your Lesson 4 program both ways:')
g.table(['Blocks', 'JavaScript'],
        [[f'<img src="{BLOCKS}g8-l4-wrap.png" width="320">', js(*MOVE)]], widths=[55, 45])
g.callout('YOU MAY HAVE SEEN THIS', [
    'You may have seen this in Game Lab: it could show your code as blocks or as typed text, and that typed text was JavaScript too.'])
g.callout('WORKED EXAMPLE', [
    'Look at the block <b>plot x [x] y [2]</b>. In JavaScript it is <span style="font-family:Courier New">led.plot(x, 2)</span>.',
    '<b>led</b> is the drawer the block comes from. <b>plot</b> is the block. The blanks go inside <b>( )</b>, in order, with a comma between them: x first, then 2.',
    'The lines inside <b>forever</b> are pushed to the right. That shows they are inside it, the same way the blocks sit inside the forever block.'])
g.p('The rules for how typed code is spelled and punctuated are called <b>syntax</b>. Blocks only snap together the right way, '
    'so you never had to think about syntax. When you type, every <b>(</b> needs a <b>)</b>, and capital letters matter.')
g.callout('THE BIG IDEA', big='Blocks and typed code are two ways to write the same program.')

g.banner('Part 1 — Match Blocks to Lines')
g.steps([
    'Go to <b>makecode.microbit.org</b>. Check that you’re signed in with Clever (top right).',
    'Under <b>My Projects</b>, open <b>L4 Move</b>. Click the play button and check that the dot still moves.',
    'At the top of the screen, click <b>JavaScript</b> (next to <b>Blocks</b>). Your blocks turn into typed code.',
    'Read the code from top to bottom. Find each block’s line. The lines are in the same order as the blocks.'])
g.p('If you added a speed variable to L4 Move in Lesson 5, your code also has lines with <b>speed</b> and two '
    '<b>input.onButtonPressed</b> parts, and the pause line says <span style="font-family:Courier New">basic.pause(speed)</span>. That’s fine. Match the blocks you have.',
    italic=True, color='#4A4F5E')
q2 = g.number('Write the line of JavaScript for each block. Row 1 is done for you.')
g.table(['Block', 'Its line of JavaScript'],
        [['set x to [0] (in on start)', f'<span style="{MONO};color:#8A8F99">let x = 0</span>'],
         ['clear screen', ''], ['plot x [x] y [2]', ''], ['pause (ms) [200]', ''],
         ['change x by [1]', ''], ['if [x > 4] then', '']],
        widths=[40, 60], fills={(0, 1): EX})
q3 = g.question('Look at the <b>{</b> and <b>}</b> marks after forever and after if. What do you think they do?',
                'I think { and } show…')
g.callout('✅ CHECK YOUR ANSWER', [
    f'When Questions {q2} and {q3} are done, open the Lesson 13 page and click <b>Check: Blocks to Lines</b>. If you missed something, add one sentence saying what you see now.'])
g.callout('IF IT DIDN’T WORK', bullets=[
    '<b>Can’t find the JavaScript switch?</b> It’s at the top center of MakeCode. If it shows <b>Python</b>, click the small arrow next to it and pick <b>JavaScript</b>.',
    '<b>Your code looks very different?</b> You may have opened a different project. Click <b>Home</b> and open <b>L4 Move</b>.',
    '<b>Can’t tell which line is which?</b> Click <b>Blocks</b>, look at the order, then switch back. The order is the same.'])

g.banner('Part 2 — Type a Change')
g.p('Switch jobs: the other partner is the Builder now. This time the Builder <b>types</b> instead of dragging blocks.')
g.callout('WORKED EXAMPLE', [
    'In JavaScript, find <span style="font-family:Courier New">200</span> and change it to <span style="font-family:Courier New">50</span>. '
    'Click <b>Blocks</b>. The pause block now says <b>pause (ms) [50]</b>, and the dot moves faster. One typed change, and the block changed too.'])
g.steps([
    'Make sure you are in <b>JavaScript</b>. Find <span style="font-family:Courier New">200</span> and change it to <span style="font-family:Courier New">50</span>.',
    'Find <span style="font-family:Courier New">led.plot(x, 2)</span>. Change it to <span style="font-family:Courier New">led.plot(2, x)</span>. Keep the comma and the space.',
    'Click <b>Blocks</b>. Look at the plot block and the pause block. Your blocks should match this picture:'])
g.img('g8-l13-column', 300)
g.steps([
    'Watch the simulator. Then download it to your micro:bit.',
    'Now make a typo on purpose. Click <b>JavaScript</b>. Delete the last <b>)</b> at the end of <span style="font-family:Courier New">basic.pause(50)</span>. Look for a red squiggly line.',
    'Put the <b>)</b> back (or press <b>Ctrl + Z</b>). Check that the red line is gone.',
    f'Click <b>Blocks</b>. Then {SHARE}. Paste it under Question 4.',
    f'{cap(SCREENSHOT)}. Click in the screenshot row under Question 4 and {PASTE}.'], start=4)
q4 = g.number('What happened after each change? Row 1 is done for you.')
g.table(['What I typed', 'What changed in the blocks', 'What happened on the micro:bit or screen'],
        [['200 → 50', '<i>The pause block says 50.</i>', '<i>The dot moves faster.</i>'],
         ['led.plot(x, 2) → led.plot(2, x)', '', ''],
         ['Deleted the last ) on the pause line', '(skip this box)', '']],
        widths=[30, 35, 35], fills={(0, 1): EX, (0, 2): EX})
g.table(None, [
    ['<b>Share link</b>', ''],
    ['<b>Screenshot of my blocks</b>', ''],
], widths=[35, 65])
g.callout('✅ CHECK YOUR ANSWER', [
    f'When Question {q4} is done, open the Lesson 13 page and click <b>Check: Type a Change</b>. If you missed something, add one sentence saying what you see now.'])
g.callout('IF IT DIDN’T WORK', bullets=[
    '<b>MakeCode won’t switch back to Blocks, or shows a warning?</b> There is a typo. Look for the red squiggly line, fix it or press <b>Ctrl + Z</b>, then try again.',
    '<b>The dot doesn’t go down the middle?</b> Check that the line says <span style="font-family:Courier New">led.plot(2, x)</span>, with the 2 first.',
    '<b>Capital letters matter.</b> <span style="font-family:Courier New">led.plot</span> works. <span style="font-family:Courier New">Led.Plot</span> doesn’t.'])

g.callout('DID YOU KNOW?', [
    'If you take CFDA in high school, you’ll type code in a language called <b>Python</b>. The loops, ifs, variables and functions you learned in blocks work the same way there. Only the syntax is different.'])

g.callout('HEADS UP', [
    '<b>Quiz 3</b> is next class. It covers Lessons 9 to 13: planning, building and testing a function library, giving credit, and typed code. Study the Quick Review and Key Words, or open the <b>Unit 1 study guide</b> on the website.'])

g.banner('Wrap Up')
g.question('Name two things that stayed the same when your blocks became typed code, and one thing that changed.',
           'Two things that stayed the same… One thing that changed…', lines=3)

g.callout('BEFORE YOU FINISH', checklist=[
    'Warm-up: Question 1 is answered.',
    'Part 1: Question 2 has a line of JavaScript for every block. Question 3 says what { and } do, and you opened the check.',
    'Part 2: Question 4 has what happened after each change, your share link and your screenshot, and you opened the check.',
    'Wrap Up: Question 5 names two things that stayed the same and one that changed.'])

g.callout('DONE EARLY?', [
    'Pick one. Write what you did below.',
    '<b>A.</b> Open <b>L5 Choices</b> and switch to JavaScript. Find the word <span style="font-family:Courier New">Heart</span> and change it to <span style="font-family:Courier New">Ghost</span>. What happened to the block?',
    '<b>B.</b> Open your Function Library project and switch to JavaScript. Find one of your functions. What word starts every function?',
    '<b>C.</b> Open the <b>Code Coach</b> Gem. Type: <i>Show me 3 short lines of micro:bit JavaScript, one at a time, and ask me which block each one is. Tell me if I’m right.</i>'])
g.response('I picked… What happened…')

g.build('g8-u1-l13')
