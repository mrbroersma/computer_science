# Grade 6 · Unit 2 · Lesson 4: Say It Again. Build: python3 -I g6-u2-l4.py
# Uses the "loops" route tester (Loop 1 — Staircase, Loop 2 — Big steps) in route-activity.js
# and Blockly Games Maze levels 1-5 (blockly.games/maze).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from guide import Guide

g = Guide('Say It Again', 6, 2, 'Algorithms and Flowcharts', 4,
          'How can a short set of instructions do a lot of work?', 'green')

g.callout('HOW THIS WORKS', [
    'You and your partner work through this guide in order. Keep the <b>Lesson 4</b> page of cs.dmcsemail.org open in another tab. It has <b>Test Your Route</b>, and it tells you when to check your answers.',
    'Partner A reads each step out loud. Switch readers at the start of each Part. Each of you types your own answers in your own copy of this guide.',
    'Your teacher can see this guide while you work. It saves by itself, so there is nothing to turn in.',
    'Stuck? 1) Reread the step. 2) Ask your partner. 3) Check the Lesson 4 page. 4) Raise your hand.'])

g.callout('📌 QUICK REVIEW — study this page for the quiz',
          big='When steps repeat, use a loop.',
          lines=['What to know:'], bullets=[
    'A <b>loop</b> repeats a set of steps a certain number of times.',
    '<b>REPEAT 4 RIGHT</b> does the same thing as RIGHT RIGHT RIGHT RIGHT.',
    'To build a loop, find the <b>pattern</b>: the group of steps that repeats. Put that group in brackets: <b>REPEAT 3 [RIGHT UP]</b>.',
    'Loops make algorithms shorter and more <b>efficient</b> to write. If the pattern has a bug, you fix it in one place.'])

g.key_words([
    ('loop', 'Instructions that repeat a set of steps.', 'REPEAT 4 RIGHT'),
    ('repeat', 'Do the same steps again. The number says how many times.', 'REPEAT 3 [RIGHT UP] moves right, up three times'),
    ('pattern', 'A group of steps that shows up again and again.', 'In RIGHT UP RIGHT UP RIGHT UP, the pattern is RIGHT UP'),
    ('efficient', 'Doing the job with less work or fewer instructions.', 'A 1-line loop instead of 8 commands'),
])

g.banner('Warm-up — Twenty Jumping Jacks')
g.question('How would you tell someone to do 20 jumping jacks without saying “jumping jack” 20 times?',
           'I would say…')

g.banner('Read This First — Loops')
g.p('In Lesson 1, every command got its own word. That works for short routes. But some algorithms repeat the same steps many times. A <b>loop</b> says the steps once and gives a number for how many times to repeat them.')
g.table(['Without a loop', 'With a loop', 'Moves'], [
    ['RIGHT RIGHT RIGHT RIGHT', '<b>REPEAT 4 RIGHT</b>', '4'],
    ['RIGHT UP RIGHT UP RIGHT UP', '<b>REPEAT 3 [RIGHT UP]</b>', '6'],
    ['UP RIGHT RIGHT UP RIGHT RIGHT', '<b>REPEAT 2 [UP RIGHT RIGHT]</b>', '6'],
], widths=[40, 40, 20])
g.p('To write a loop, look for the <b>pattern</b>: the group of steps that repeats. Count how many times it repeats. Put the group in [brackets] after <b>REPEAT</b> and the number. On the Lesson 4 page, Test Your Route understands loops written this way.')
g.callout('THE BIG IDEA', big='Find the pattern. Say it once. Repeat it.')

g.banner('Part 1 — Spot the Pattern')
g.p('Each route below has a pattern. Rewrite it as a loop.')
g.q += 1
g.p(f'<b>{g.q}.</b> Fill in the table.')
q2 = g.q
g.table(['Route', 'The pattern that repeats', 'Loop version'], [
    ['A. DOWN DOWN DOWN', '', ''],
    ['B. UP RIGHT UP RIGHT UP RIGHT UP RIGHT', '', ''],
    ['C. RIGHT RIGHT DOWN RIGHT RIGHT DOWN RIGHT RIGHT DOWN', '', ''],
    ['D. LEFT UP UP LEFT UP UP', '', ''],
], widths=[40, 30, 30])
g.callout('✅ CHECK YOUR ANSWERS', [
    f'When Question {q2} is done (not before), open the Lesson 4 page and click <b>Check: Spot the Pattern</b>. Don’t erase your answers. If you missed one, write the correct loop next to yours.'])

g.banner('Part 2 — Loop the Staircase')
g.steps([
    'On the Lesson 4 page, find <b>Test Your Route</b> and choose <b>Loop 1 — Staircase</b>. Look at the grid. The blocked squares make a staircase from A5 up to E1.',
    'Trace the path with your finger. What group of moves repeats?',
    'Type a route that uses a loop and click <b>Run route</b>. If it misses, change it and run it again.'])
g.q += 1
g.p(f'<b>{g.q}.</b> Record your Staircase route.')
g.table(None, [
    ['<b>The route without a loop</b>', ''],
    ['<b>My loop</b>', ''],
    ['<b>Website message</b>', ''],
    ['<b>Number of moves the robot made</b>', ''],
    ['<b>Which version is shorter, and which is easier to read? Why?</b>', ''],
], widths=[40, 60])

g.banner('Part 3 — Loops in a Real Game')
g.p('<b>Blockly Games Maze</b> is a free coding game. You snap blocks together to move a character through a maze. It uses a different kind of loop: <b>repeat until</b> keeps repeating until the character reaches the goal, instead of a set number of times.')
g.steps([
    'Open a new tab and go to <b>blockly.games/maze</b>. You don’t need an account.',
    'Do levels 1 to 5. Drag blocks into the workspace, snap them together and click <b>Run Program</b>. If the character crashes, click <b>Reset</b>, change your blocks and try again.',
    'On each level, try to use as few blocks as you can. Look for the pattern and use <b>repeat until</b>.',
    'When you solve level 5, take a screenshot of your blocks: press <b>Ctrl + Shift + Show windows</b> and drag a box around them. The screenshot is copied, so click in the box under Question 4 and press <b>Ctrl + V</b>.'])
g.q += 1
g.p(f'<b>{g.q}.</b> Record your Blockly Maze work.')
g.table(None, [
    ['<b>Highest level I solved</b>', ''],
    ['<b>The level where a loop helped most, and why</b>', ''],
    ['<b>My level 5 blocks (paste your screenshot)</b>', ''],
], widths=[40, 60])
g.callout('DID YOU KNOW?', [
    'A video game redraws the screen about 60 times every second. It does this with a loop that runs the whole time you play. Without loops, a game would need millions of copies of the same instructions.'])

g.banner('Wrap Up')
g.question('Suppose the pattern in your Staircase loop had a mistake. Why is it easier to fix in the loop version than in the long version?',
           'In the loop version I only have to… In the long version I would have to…', lines=3)

g.callout('BEFORE YOU FINISH', checklist=[
    'Warm-up: Question 1 is answered.',
    'Part 1: Question 2 has a pattern and a loop for all four routes, and you opened the check.',
    'Part 2: Question 3 has both versions of the Staircase route, the website message and which version is easier to read.',
    'Part 3: Question 4 has your highest Blockly Maze level and a screenshot of your level 5 blocks.',
    'Wrap Up: Question 5 compares fixing a loop with fixing the long version.'])

g.callout('DONE EARLY?', [
    'In Test Your Route on the Lesson 4 page, choose <b>Loop 2 — Big steps</b>. Find the pattern and solve it with one loop. Then keep going in Blockly Games Maze: how far can you get?'])
g.response('My Big Steps loop… Website message… Highest Blockly level…')

g.build('g6-u2-l4')
