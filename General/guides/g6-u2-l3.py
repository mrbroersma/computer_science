# Grade 6 · Unit 2 · Lesson 3: Break It Down. Build: python3 -I g6-u2-l3.py
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from guide import Guide

g = Guide('Break It Down', 6, 2, 'Algorithms and Flowcharts', 3,
          'How do you solve a problem that’s too big to solve at once?', 'green')

g.callout('HOW THIS WORKS', [
    'You and your partner work through this guide in order. Keep the <b>Lesson 3</b> page of bro.dmcsemail.org open in another tab. It tells you when to check your answers.',
    'Partner A reads each step out loud. Switch readers at the start of each Part. Each of you types your own answers in your own copy of this guide.',
    'Your teacher can see this guide while you work. It saves by itself, so there is nothing to turn in.',
    'Stuck? 1) Reread the step. 2) Ask your partner. 3) Check the Lesson 3 page. 4) Raise your hand.'])

g.callout('📌 QUICK REVIEW — study this page for the quiz',
          big='Big problems are small problems stacked together.',
          lines=['What to know:'], bullets=[
    'To <b>decompose</b> a problem means to break it into smaller parts called <b>subtasks</b>.',
    'Each subtask is small enough to plan, do and check on its own.',
    'Some subtasks have to happen in a certain <b>order</b>. Others can happen in any order.',
    'Programmers decompose every big program. If something goes wrong, they only have to fix one small part.'])

g.key_words([
    ('decompose', 'Break a big problem into smaller parts.', 'Splitting “clean my room” into bed, floor, desk and closet'),
    ('subtask', 'One of the smaller parts of a big task.', '“Make the bed”'),
    ('step', 'One action inside a subtask.', '“Pull the blanket up to the pillow”'),
    ('order', 'Which subtasks must come before others.', 'You buy the supplies before you decorate'),
])

g.banner('Warm-up — A Big Job')
g.question('Think of a big job you have done, like cleaning your room or a school project. What smaller jobs did you split it into?',
           'The big job was… I split it into…')

g.banner('Read This First — One Piece at a Time')
g.p('“Make breakfast” sounds like one job. It’s really several smaller ones:')
g.table(['Big task', 'Subtasks', 'Steps for one subtask: “Make toast”'], [
    ['<b>Make breakfast</b>', 'Make toast · Pour juice · Set the table · Clean up', '1. Put two slices of bread in the toaster.<br>2. Push the lever down.<br>3. When it pops up, put the toast on a plate.'],
], widths=[20, 35, 45])
g.p('When you <b>decompose</b> a problem, you break it into subtasks. Then you break a subtask into steps. You keep going until every step is small enough that someone could do it without asking a question.')
g.p('Order matters for some subtasks. You can’t clean up before you cook. But you could pour the juice before or after the toast. Programmers decompose every big program the same way, so each part can be built and tested on its own.')
g.callout('THE BIG IDEA', big='Big problems are small problems stacked together.')

g.banner('Part 1 — Break Down the Game Afternoon')
g.p('Your class is hosting a game afternoon for the 5th graders in the gym. It’s a big job. Your partner and you are in charge of planning it.')
g.steps([
    'With your partner, list the subtasks for the game afternoon. Think about before, during and after the event.',
    'Write each subtask in the table. Each one should be something one person or a small group could finish.'])
g.q += 1
g.p(f'<b>{g.q}.</b> List at least 6 subtasks.')
g.table(['#', 'Subtask'], [[str(i), ''] for i in range(1, 9)], widths=[8, 92])
g.callout('CHECK YOURSELF', checklist=[
    'You have at least 6 subtasks.',
    'Each subtask is one job, not a whole plan. “Set up the games” is a subtask. “Do everything in the gym” is too big.'])

g.banner('Part 2 — Put It in Order')
g.steps([
    'Look at your subtasks. Which ones must happen before others? For example, the games have to be chosen before anyone sets them up.',
    'Rewrite your subtasks in an order that works. For each one, write which subtask has to happen before it, or “any time” if order doesn’t matter.'])
g.q += 1
g.p(f'<b>{g.q}.</b> Put your subtasks in order.')
q3 = g.q
g.table(['Order', 'Subtask', 'Has to happen after…'], [[str(i), '', ''] for i in range(1, 9)], widths=[10, 50, 40])
g.question('Name one pair of subtasks where the order matters, and one pair where it doesn’t. Explain why.',
           'Order matters for… because… Order doesn’t matter for… because…')
g.callout('✅ CHECK YOUR ANSWER', [
    f'When Questions {q3} and {q3 + 1} are done (not before), open the Lesson 3 page and click <b>Check: Order Matters</b>. Compare it with your plan. Don’t erase your answers. If you find a subtask in the wrong place, add a note to Question {q3 + 1}.'])

g.banner('Part 3 — Precise Steps')
g.p('One subtask is “Make a welcome sign.” Your job is to write the steps for making the sign as a Google Slides slide. Your partner will follow your steps <b>exactly</b> on their Chromebook.')
g.steps([
    'On your own, write the steps in the table below. Start from an open Chromebook with nothing open. Your sign must say <b>Welcome, 5th Graders!</b> in large letters.',
    'Give your partner your steps. They follow each step exactly as written, without asking you questions. Watch quietly.',
    'Where did your partner get stuck or do something you didn’t mean? Fix that step.',
    'Switch and follow your partner’s steps.'])
g.q += 1
g.p(f'<b>{g.q}.</b> My steps for “Make a welcome sign.”')
g.table(['Step', 'What to do'], [[str(i), ''] for i in range(1, 9)], widths=[10, 90])
g.question('Where did your partner get stuck or do something you didn’t expect? How did you fix that step?',
           'My partner got stuck at step… because… I changed it to…')
g.callout('DID YOU KNOW?', [
    'Big apps are built by teams. Each person or small group builds one subtask, like the login screen or the search bar. The parts only fit together because someone decomposed the app first.'])

g.banner('Wrap Up')
g.question('Why is a big task easier to test and fix after you break it into subtasks? Use the game afternoon in your answer.',
           'Breaking it down helps because… For example, if…', lines=3)

g.callout('BEFORE YOU FINISH', checklist=[
    'Warm-up: Question 1 names a big job and its smaller jobs.',
    'Part 1: Question 2 lists at least 6 subtasks.',
    'Part 2: Question 3 puts them in order, Question 4 explains when order matters, and you opened the check.',
    'Part 3: Question 5 has your sign steps, and Question 6 explains one fix.',
    'Wrap Up: Question 7 uses the game afternoon.'])

g.callout('DONE EARLY?', [
    'Pick one more subtask from your list, like “Choose the games.” Decompose it into at least 4 steps. Could a 5th grader follow them?'])
g.response('Subtask: … Step 1… Step 2… Step 3… Step 4…', lines=3)

g.build('g6-u2-l3')
