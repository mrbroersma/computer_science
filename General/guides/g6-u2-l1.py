# Grade 6 · Unit 2 · Lesson 1: Program Your Partner. Build: python3 -I g6-u2-l1.py
# Lesson page: grades/g6.js (key g6-u2-l1). The route tester is route-activity.js.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from guide import Guide

g = Guide('Program Your Partner', 6, 2, 'Algorithms and Flowcharts', 1,
          'How do you write instructions a robot can follow exactly?', 'green')

g.callout('HOW THIS WORKS', [
    'You and your partner work through this guide in order. Keep the <b>Lesson 1</b> page of bro.dmcsemail.org open in another tab. It has the <b>Test Your Route</b> tool, and it tells you when to check your answers.',
    'Partner A reads each step out loud. Switch readers at the start of each Part. Each of you types your own answers in your own copy of this guide.',
    'Your teacher can see this guide while you work. It saves by itself, so there is nothing to turn in.',
    'Stuck? 1) Reread the step. 2) Ask your partner. 3) Check the Lesson 1 page. 4) Raise your hand.'])

g.callout('📌 QUICK REVIEW — study this page for the quiz',
          big='A computer does exactly what you say, in the order you say it.',
          lines=['What to know:'], bullets=[
    'An <b>algorithm</b> is a set of steps for doing a task. A route for a robot is an algorithm.',
    'Each <b>command</b> is one instruction. A robot can’t guess what you meant, so every step has to be written down.',
    'The <b>sequence</b> (order) matters. The same commands in a different order can send the robot somewhere else.',
    'A <b>bug</b> is a mistake that causes an unexpected result. <b>Debugging</b> means finding the bug, fixing it and testing again.'])

g.key_words([
    ('algorithm', 'A set of steps for doing a task.', 'A recipe, or a route for the robot'),
    ('command', 'One instruction the robot can follow.', 'RIGHT moves the robot one square to the right'),
    ('sequence', 'The order of the steps.', 'RIGHT then UP can take a different path from UP then RIGHT'),
    ('bug', 'A mistake that causes an unexpected result.', 'A command that sends the robot into a blocked square'),
    ('debugging', 'Finding the cause of a bug, fixing it and testing again.', 'Swapping two commands, then running the route again'),
])

g.banner('Warm-up — Go to the Door')
g.p('Imagine telling a robot, “Go to the door.” A person knows what you mean. A robot doesn’t.')
g.question('What could go wrong if a robot followed “Go to the door” exactly? Write one more precise instruction.',
           'The robot might… A clearer instruction would be…')

g.banner('Read This First — Commands and Order')
g.p('A robot can only follow commands it understands. Today the robot knows four commands, and each one moves it <b>one square</b>:')
g.table(['Command', 'What the robot does'], [
    ['<b>UP</b>', 'Moves one square toward row 1'],
    ['<b>DOWN</b>', 'Moves one square toward row 5'],
    ['<b>LEFT</b>', 'Moves one square toward column A'],
    ['<b>RIGHT</b>', 'Moves one square toward column E'],
], widths=[25, 75])
g.p('The robot stops if a command would send it off the grid or onto a blocked square. It doesn’t skip that command and keep going. It just stops, the way a real program stops at an error.')
g.p('Your list of commands is an algorithm. If the robot ends up in the wrong place, the bug is in the algorithm, not in the robot. The robot did exactly what you wrote.')
g.callout('THE BIG IDEA', big='The robot isn’t wrong. The instructions are.')

g.banner('Part 1 — Write and Test a Route')
g.p('The robot starts at <b>A5</b> and needs to reach the goal at <b>E2</b>. <b>B4</b> is blocked.')
START, GOAL, BLOCK = ('#E5F2E5', '#1F5522'), ('#E8F4EC', '#2E8B57'), ('#F9E3E1', '#B42B2B')
grid = [[str(r)] + [''] * 5 for r in range(1, 6)]
grid[4][1], grid[1][5], grid[3][2] = '<b>START</b>', '<b>GOAL</b>', '<b>BLOCKED</b>'
g.table(['', 'A', 'B', 'C', 'D', 'E'], grid,
        fills={(4, 1): START, (1, 5): GOAL, (3, 2): BLOCK,
               **{(r, 0): ('#1F2A44', '#FFFFFF') for r in range(5)}},
        widths=[10, 18, 18, 18, 18, 18])
g.steps([
    'On your own, write a route from A5 to E2 in the first row of the table below. Use one command per step.',
    'Read your commands to your partner. Your partner traces them on the grid with a finger, exactly as written, and says where the robot stopped. Then switch: trace your partner’s route.',
    'On the Lesson 1 page, find <b>Test Your Route</b>. Choose <b>Original guide route</b>, type your commands and click <b>Run route</b>.',
    'Copy the message the website shows into the table.'])
g.q += 1
g.p(f'<b>{g.q}.</b> Record your route test.')
g.table(None, [
    ['<b>Commands I wrote</b>', ''],
    ['<b>Where my partner said the robot stopped</b>', ''],
    ['<b>Website message (copy it exactly)</b>', ''],
], widths=[40, 60])
g.callout('CHECK YOURSELF', checklist=[
    'Every step in your route is one command: UP, DOWN, LEFT or RIGHT.',
    'Your partner followed your commands without adding or skipping any.',
    'If your partner and the website disagreed, you found out why.'])

g.banner('Part 2 — Find the Bug')
g.p('Here is a route someone else wrote for the same grid. It has a bug.')
g.p('<b>RIGHT, UP, RIGHT, RIGHT, RIGHT, UP, UP</b>', center=True)
g.steps([
    'In Test Your Route, choose <b>Original guide route</b>, type the route above and click <b>Run route</b>. Read the message.',
    'Find the step that caused the problem. Swap two neighboring commands so the robot goes around the blocked square.',
    'Click <b>Reset robot</b>, then run your fixed route.'])
g.q += 1
g.p(f'<b>{g.q}.</b> Record both runs and explain your fix.')
q3 = g.q
g.table(None, [
    ['<b>First run: website message</b>', ''],
    ['<b>I swapped steps … and … because…</b>', ''],
    ['<b>Fixed run: website message</b>', ''],
], widths=[40, 60])
g.callout('✅ CHECK YOUR ANSWER', [
    f'When Question {q3} is done (not before), open the Lesson 1 page and click <b>Check: Test Your Directions</b>. Don’t erase your answer. If you missed something, add one sentence to Question {q3} explaining what you see now.'])
g.callout('DID YOU KNOW?', [
    'Engineers who drive rovers on Mars can’t steer them live, because a signal takes several minutes to get there. They plan a list of commands, check it carefully, and send it. The rover follows the list exactly.'])

g.banner('Part 3 — Turn the Corner')
g.steps([
    'In Test Your Route, choose <b>Practice 1 — Turn the corner</b>. Look at the new start, goal and blocked square on the grid.',
    'Write a route, type it in and click <b>Run route</b>.',
    'If the robot misses the goal, change your commands and run it again.'])
g.q += 1
g.p(f'<b>{g.q}.</b> Record your Practice 1 route.')
g.table(None, [
    ['<b>Commands I entered</b>', ''],
    ['<b>Final website message</b>', ''],
    ['<b>One change I made (if I retried)</b>', ''],
], widths=[40, 60])

g.banner('Wrap Up')
g.question('In Part 2, how did changing the order of two commands change where the robot went? Use a square from the grid in your answer.',
           'Before the swap, the robot tried to move onto… After the swap, it…', lines=3)

g.callout('BEFORE YOU FINISH', checklist=[
    'Warm-up: Question 1 has a more precise instruction.',
    'Part 1: Question 2 has your commands, where your partner said the robot stopped, and the website message.',
    'Part 2: Question 3 has both website messages and the two steps you swapped, and you opened the check.',
    'Part 3: Question 4 has your Practice 1 commands and the final website message.',
    'Wrap Up: Question 5 uses a square from the grid.'])

g.callout('DONE EARLY?', [
    'In Test Your Route, try <b>Practice 2 — Find a detour</b> and <b>Practice 3 — Through the gap</b>. Before each run, predict where the robot will stop.',
    'Then go to <b>blockly.games/maze</b> and try levels 1 to 3. Instead of typing commands, you snap blocks together. Record how far you got.'])
g.response('Practice 2 route… Practice 3 route… Highest Blockly Maze level…', lines=2)

g.build('g6-u2-l1')
