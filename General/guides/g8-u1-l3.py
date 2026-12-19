# Grade 8 · Unit 1 · Lesson 3: Two Conditions at Once. Build: python3 -I g8-u1-l3.py
# Rewritten 2026-12-10 in the "Keep it simple" style (model: g8-u1-l2.py): students have never coded before.
# One idea per Part: Part 1 = an if block with one condition, Part 2 = joining two with or / and.
# Master Doc: 1m20YfUIPneSahiEY2XHUXHv8BdgGliTj6HA3zGM3sQg (steps made into Docs checklists after upload). Edit that Doc in place.
# not, the border, the diagonal and the Gem moved to Done Early.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from guide import Guide, SHARE, SCREENSHOT, PASTE, cap

g = Guide('Two Conditions at Once', 8, 1, 'Code Studio', 3,
          'How can a program check more than one thing before it acts?', 'blue', ai=True)

EX = ('#FFFFFF', '#8A8F99')  # gray "done for you" cells


def code(*lines):
    """A block program shown as indented text."""
    pad = lambda s: s.replace('  ', '&nbsp;&nbsp;&nbsp;&nbsp;')
    g.table(None, [['<span style="font-family:Courier New">' + '<br>'.join(pad(l) for l in lines) + '</span>']])


g.callout('HOW THIS WORKS', [
    'Work with your partner, in order. Keep the <b>Lesson 3</b> page of bro.dmcsemail.org open in another tab.',
    'Partner A reads out loud. Switch readers each Part. You each build on your own Chromebook and type in your own guide. You share one micro:bit.',
    'Stuck? Reread the step. Ask your partner. Ask the <b>Code Coach</b> Gem (link on the lesson page). Then raise your hand.'])

g.callout('📌 QUICK REVIEW — study this page for the quiz',
          big='The loop visits every LED. The if block decides which ones light.',
          lines=['What to know:'], bullets=[
    'A <b>condition</b> is a question that is true or false, like <b>x = 0</b>.',
    'An <b>if block</b> runs the blocks inside it only when its condition is true.',
    '<b>or</b> is true when at least one part is true. <b>and</b> is true only when both parts are true.'])

g.key_words([
    ('condition', 'A question that is either true or false.', 'x = 0 is true at (0, 3)'),
    ('if block', 'Runs the blocks inside it only when the condition is true.', 'if x = 0 then plot'),
    ('or', 'True when at least one part is true.', 'x = 0 or y = 0 is true at (0, 2)'),
    ('and', 'True only when both parts are true.', 'x = 0 and y = 0 is true only at (0, 0)'),
])

g.banner('Warm-up — Recess Rule')
g.question('Here is a rule: <i>You can go to recess if you finished your work <b>and</b> it isn’t raining.</i> '
           'Today you finished your work, but it is raining. Can you go to recess? Why or why not?',
           'Yes / No, because…')

g.banner('Read This First — What Is a Condition?')
g.p('In Lesson 2, your nested loop lit all 25 LEDs. What if you only want some of them? You need a <b>condition</b>.')
g.p('A condition is a question with only two answers: <b>true</b> or <b>false</b>.')
g.p('Take the condition <b>x = 0</b>. It asks: is x equal to 0? At (0, 3), x is 0, so it is true. At (2, 3), x is 2, so it is false.')
g.p('An <b>if block</b> holds a condition. The blocks inside it run only when the condition is true. Here is the Lesson 2 loop with an if block added:')
code('for y from 0 to 4', '  for x from 0 to 4', '    if [x = 0] then', '      plot x [x] y [y]')
g.p('The loop still visits all 25 LEDs. At each one, the if block asks its question. The LED lights only if the answer is true.')
g.callout('WORKED EXAMPLE', ['Here are four of the 25 LEDs:'])
g.table(['Point (x, y)', 'Is x = 0 true?', 'Does it light?'], [
    ['(0, 0)', 'true', 'yes'],
    ['(1, 0)', 'false', 'no'],
    ['(0, 1)', 'true', 'yes'],
    ['(4, 2)', 'false', 'no'],
], widths=[34, 33, 33])
g.p('Every LED where x is 0 lights. Together they make the left column.')
g.callout('THE BIG IDEA', big='The loop visits every LED. The if block decides which ones light.')

g.banner('Part 1 — One Condition')
g.p('Now you try. This program has a different condition: <b>y = 4</b>. <b>Don’t build it yet.</b>')
code('for y from 0 to 4', '  for x from 0 to 4', '    if [y = 4] then', '      plot x [x] y [y]')
g.number('For each point, is y = 4 true or false? Does the LED light? Row 1 is done for you.')
q2 = g.q
g.table(['Point (x, y)', 'Is y = 4 true?', 'Does it light?'],
        [['(2, 4)', '<i>true</i>', '<i>yes</i>'], ['(4, 0)', '', ''], ['(0, 4)', '', ''], ['(3, 3)', '', ''], ['(4, 4)', '', '']],
        widths=[34, 33, 33], fills={(0, 1): EX, (0, 2): EX})
g.callout('LOCK IN, THEN CHECK', [
    f'When Question {q2} is done, open the Lesson 3 page and click <b>Check: One Condition</b>. Don’t change your answers.'])
g.p('Now build it.')
g.steps([
    'Go to <b>makecode.microbit.org</b>. Check that you’re signed in with Clever (top right).',
    'Click <b>New Project</b>. Name it <b>L3 Conditions</b>.',
    'Click <b>Variables</b>, then <b>Make a Variable</b>. Name it <b>y</b>.',
    'Make another variable. Name it <b>x</b>.',
    'Click <b>Loops</b>. Drag a <b>for index from 0 to 4</b> into <b>on start</b>. This is the outer loop.',
    'Click the word <b>index</b> on it. Pick <b>y</b>.',
    'Drag a second <b>for index from 0 to 4</b> inside the first one. This is the inner loop.',
    'Click the word <b>index</b> on it. Pick <b>x</b>.',
    'Click <b>Logic</b>. Drag <b>if true then</b> inside the inner loop.',
    'Click <b>Logic</b>. Drag the <b>0 = 0</b> block onto the word <b>true</b>.',
    'Click <b>Variables</b>. Drag <b>y</b> onto the first 0.',
    'Click the second 0. Type <b>4</b>. Your if block now says <b>if y = 4 then</b>.',
    'Click <b>Led</b>. Drag <b>plot x [0] y [0]</b> inside the if block.',
    'Click <b>Variables</b>. Drag <b>x</b> onto the 0 after x.',
    'Drag <b>y</b> onto the 0 after y.',
    'Watch the simulator. Then download it to your micro:bit.'])
g.question('What shape lit up? Did it match your answers in Question 2?',
           'The LEDs made… It matched / didn’t match because…')

g.banner('Part 2 — Two Conditions: or, and')
g.p('Sometimes one question isn’t enough. You can join two conditions into one with <b>or</b> or <b>and</b>.')
g.table(['Word', 'It is true when…', 'Like this rule'], [
    ['<b>or</b>', 'at least one part is true', 'You can sit here if you’re in 8th grade <b>or</b> you have a pass.'],
    ['<b>and</b>', 'both parts are true', 'You can go to recess if you finished your work <b>and</b> it isn’t raining.'],
], widths=[14, 30, 56])
g.callout('WORKED EXAMPLE', ['Look at the point (0, 2). Here x is 0 and y is 2.'])
g.table(['Condition', 'At (0, 2)', 'Why'], [
    ['x = 0', 'true', 'x is 0.'],
    ['y = 0', 'false', 'y is 2, not 0.'],
    ['x = 0 <b>or</b> y = 0', 'true', 'One part is true. That is enough for or.'],
    ['x = 0 <b>and</b> y = 0', 'false', 'Only one part is true. and needs both.'],
], widths=[30, 20, 50])
g.number('For each point, write true or false. Row 1 is done for you.')
q4 = g.q
g.table(['Point (x, y)', 'x = 0 or y = 0', 'x = 0 and y = 0'],
        [['(0, 2)', '<i>true</i>', '<i>false</i>'], ['(3, 0)', '', ''], ['(0, 0)', '', ''], ['(2, 2)', '', '']],
        widths=[34, 33, 33], fills={(0, 1): EX, (0, 2): EX})
g.p('Hint: for or, ask “is at least one part true?” For and, ask “are both parts true?”', italic=True, color='#4A4F5E')
g.callout('LOCK IN, THEN CHECK', [
    f'When Question {q4} is done, open the Lesson 3 page and click <b>Check: Or and And</b>. Don’t change your answers.'])
g.p('Now change your program to use <b>or</b>.')
g.steps([
    'Drag the <b>y = 4</b> block out of the if block. Drop it on an empty spot.',
    'Click the 4 in that block. Type <b>0</b>. It now says <b>y = 0</b>.',
    'Click <b>Logic</b>. Drag the <b>or</b> block into the empty spot in the if block.',
    'Drag your <b>y = 0</b> block into the right side of <b>or</b>.',
    'Click <b>Logic</b>. Drag a <b>0 = 0</b> block into the left side of <b>or</b>.',
    'Click <b>Variables</b>. Drag <b>x</b> onto its first 0. Your if block now says <b>if x = 0 or y = 0 then</b>.',
    'Watch the simulator. Then download it to your micro:bit.',
    'Click the word <b>or</b>. Pick <b>and</b> from the list.',
    'Watch the simulator. Then download it to your micro:bit.',
    f'{cap(SHARE)}. Paste it under Question 5.',
    f'{cap(SCREENSHOT)}. Click in the screenshot row under Question 5 and {PASTE}.'])
g.number('My or and and programs.')
g.table(None, [
    ['<b>What lit up with or</b>', ''],
    ['<b>What lit up with and</b>', ''],
    ['<b>Share link</b>', ''],
    ['<b>Screenshot of my blocks</b>', ''],
], widths=[40, 60])
g.callout('CHECK YOURSELF', checklist=[
    'With <b>or</b>, 9 LEDs light on your real micro:bit: the top row and the left column.',
    'With <b>and</b>, only 1 LED lights: the top-left corner, (0, 0).'])
g.callout('DID YOU KNOW?', [
    'Search engines use or and and too. Programmers call these <b>Boolean</b> conditions. They are named after George Boole. He worked out the math of true and false in the 1850s.'])

g.banner('Wrap Up')
g.question('Explain the difference between or and and. Use a point from your program as an example.',
           'With or, the point (…, …)… With and, it…', lines=3)

g.callout('BEFORE YOU FINISH', checklist=[
    'Warm-up: Question 1 is answered.',
    'Part 1: Question 2 has true or false for every point, and you opened the check. Question 3 says what shape lit up.',
    'Part 2: Question 4 has true or false for every point, and you opened the check. Question 5 has what lit up, your share link and your screenshot.',
    'Wrap Up: Question 6 explains or and and with a point from your program.'])

g.callout('DONE EARLY?', [
    'Pick one. Write what you did below.',
    '<b>A.</b> Draw a <b>border</b>, the outside ring of LEDs. Use <b>x = 0 or x = 4 or y = 0 or y = 4</b>. To join four parts, put an or block inside another or block.',
    '<b>B.</b> Draw a <b>diagonal</b> line from the top-left to the bottom-right. Hint: on that line, x and y are always the same. Then try the <b>not</b> block from Logic. It flips true and false. What does <b>not</b> your diagonal draw?',
    '<b>C.</b> Open the <b>Code Coach</b> Gem. Type: <i>Give me a condition with or or and, and 3 points on a micro:bit. Ask me if each point is true or false. Don’t tell me until I answer.</i>'])
g.response('I picked… What happened…')

g.build('g8-u1-l3')
