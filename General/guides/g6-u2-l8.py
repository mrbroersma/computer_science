# Grade 6 · Unit 2 · Lesson 8: Algorithms All Around. Build: python3 -I g6-u2-l8.py
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from guide import Guide

GRAY = ('#F1F2F4', '#6B7280')

g = Guide('Algorithms All Around', 6, 2, 'Algorithms and Flowcharts', 8,
          'Where are algorithms hiding in the world around me?', 'green')

g.callout('HOW THIS WORKS', [
    'You and your partner work through this guide in order. Keep the <b>Lesson 8</b> page of bro.dmcsemail.org open in another tab. It tells you when to check your answers.',
    'Partner A reads each step out loud. Switch readers at the start of each Part. Each of you draws your own flowchart and types your own answers in your own copy of this guide.',
    'Quiz 2 (Lessons 6 to 8) comes after this lesson. The Quick Review boxes in your guides are what to study.',
    'Stuck? 1) Reread the step. 2) Ask your partner. 3) Check the Lesson 8 page. 4) Raise your hand.'])

g.callout('📌 QUICK REVIEW — study this page for the quiz',
          big='Every machine that “decides” is following an algorithm someone wrote.',
          lines=['What to know:'], bullets=[
    'A <b>system</b> is a set of parts that work together, like a traffic light or a vending machine.',
    'Systems take <b>inputs</b> (information in), make <b>decisions</b>, and produce <b>outputs</b> (what comes out or happens).',
    'An <b>edge case</b> is an unusual situation, like pressing a button before paying. A computer only handles it if someone planned for it.'])

g.key_words([
    ('system', 'A set of parts that work together to do a job.', 'A traffic light'),
    ('input', 'Information that goes into a system.', 'A coin, a button press, a car driving up'),
    ('output', 'What comes out of a system or what it does.', 'A snack drops, the light turns green'),
    ('edge case', 'An unusual situation the algorithm still has to handle.', 'Pressing B4 when B4 is sold out'),
])

g.banner('Warm-up — Machines That Decide')
g.question('Name two machines you used this week that seemed to “decide” something on their own. What did they decide?',
           '1) … decided … 2) … decided …')

g.banner('Read This First — Inputs, Decisions, Outputs')
g.p('A vending machine isn’t smart. It follows an algorithm someone wrote. Here it is in pieces:')
g.table(['Inputs (what goes in)', 'Decisions (the questions it asks)', 'Outputs (what comes out)'], [
    ['Coins or a card · The button you press', 'Is there enough money? · Is that item in stock?', 'The snack · Your change · A message like “Sold out”'],
], widths=[33, 34, 33])
g.p('The person who wrote the algorithm had to think about <b>every</b> case, not just the normal one. What if someone presses a button before paying? What if they pay too much? These unusual situations are called <b>edge cases</b>. If nobody planned for one, the machine might keep your money and give you nothing.')
g.callout('THE BIG IDEA', big='A computer only handles the cases someone planned for.')

g.banner('Part 1 — Take It Apart')
g.number('Fill in the inputs, decisions and outputs for each system. The first one is done for you.')
q2 = g.q
g.table(['System', 'Inputs', 'Decisions', 'Outputs'], [
    ['Traffic light at a corner', 'A timer · A car waiting on the side street', 'Has the green lasted long enough? Is a car waiting?', 'The light changes color'],
    ['Automatic door at a store', '', '', ''],
    ['Crosswalk button', '', '', ''],
    ['Microwave', '', '', ''],
], widths=[22, 26, 30, 22], fills={(0, c): GRAY for c in range(4)})
g.callout('LOCK IN, THEN CHECK', [
    f'Agree with your partner on Question {q2} before you check. Then open the Lesson 8 page and click <b>Check: Take It Apart</b>. Your words can be different, but they should mean the same thing.'])

g.banner('Part 2 — Draw a System')
g.p('Pick <b>one</b> system: a vending machine, an automatic door, a crosswalk button, or a microwave. You will draw the algorithm it follows.')
g.steps([
    '<b>Plan first.</b> List its inputs, its decisions in order, and its outputs.',
    '<b>Draw it.</b> Click inside the green box under Question 3 and choose <b>Insert → Drawing → + New</b>. Use ovals for Start and each ending, rectangles for steps, diamonds for decisions and arrows to connect them.',
    'Include <b>at least two decisions</b>. Label every arrow out of a diamond Yes or No. Then click <b>Save and close</b>.',
])
g.question('My system flowchart.', 'Insert your drawing in this box.', lines=6)
g.callout('CHECK YOURSELF', checklist=[
    'There are at least two diamonds, and every diamond has a Yes and a No arrow.',
    'Every path reaches an ending. There are no dead ends or infinite loops.'])

g.banner('Part 3 — Edge Cases')
g.callout('WORKED EXAMPLE', [
    'Edge case for a vending machine: <i>“Someone presses B4 before putting in any money.”</i> Does the flowchart handle it? If the first decision is “Is there enough money?” then yes: No → show “Insert money.”'])
g.steps([
    'Think of <b>three</b> edge cases for your system. Ask “What if…?”',
    'Read each one to your partner. Your partner traces your flowchart. Does it handle the edge case, or does it get stuck or do the wrong thing?',
    'If your flowchart doesn’t handle one, click it, then <b>Edit</b>, and add a decision or step so it does.',
], start=4)
g.number('My edge cases.')
g.table(['Edge case (What if…?)', 'Does my flowchart handle it?', 'What I added (if anything)'], [
    ['', '', ''], ['', '', ''], ['', '', ''],
], widths=[40, 25, 35])

g.banner('Wrap Up')
g.question('Why does a computer need a plan for every possible case, while a person doesn’t? Use one of your edge cases.',
           'A computer needs a plan for every case because… A person could… For example, in my flowchart…', lines=3)

g.callout('BEFORE YOU FINISH', checklist=[
    'Warm-up: Question 1 is answered.',
    'Part 1: Question 2 has inputs, decisions and outputs for all three systems, and you opened the check.',
    'Part 2: Question 3 has your flowchart with at least two decisions and every arrow labeled.',
    'Part 3: Question 4 has three edge cases, and your flowchart handles all three.',
    'Wrap Up: Question 5 uses one of your edge cases.'])

g.callout('DONE EARLY?', [
    'Find an algorithm at home or school that has a bug: something that does the wrong thing in an edge case (a door that closes on you, a game that freezes). Describe the edge case and how you would fix the algorithm.'])
g.response('The system is… The edge case is… I would fix it by…')

g.build('g6-u2-l8')
