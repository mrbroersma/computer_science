# Grade 6 · Unit 2 · Lesson 6: More Than One Choice. Build: python3 -I g6-u2-l6.py
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from guide import Guide

g = Guide('More Than One Choice', 6, 2, 'Algorithms and Flowcharts', 6,
          'What happens when an algorithm has to make several decisions?', 'green')

g.callout('HOW THIS WORKS', [
    'You and your partner work through this guide in order. Keep the <b>Lesson 6</b> page of bro.dmcsemail.org open in another tab. It tells you when to check your answers.',
    'Partner A reads each step out loud. Switch readers at the start of each Part. Each of you makes your own flowchart and types your own answers in your own copy of this guide.',
    'Your teacher can see this guide while you work. It saves by itself, so there is nothing to turn in.',
    'Stuck? 1) Reread the step. 2) Ask your partner. 3) Check the Lesson 6 page. 4) Raise your hand.'])

g.callout('📌 QUICK REVIEW — study this page for the quiz',
          big='Every decision needs a path for each answer, and every ending needs a test.',
          lines=['What to know:'], bullets=[
    'A flowchart can have many decisions. Each answer leads down its own <b>path</b> to an <b>ending</b>.',
    'Every diamond needs <b>two</b> labeled arrows, Yes and No. A missing arrow leaves the computer stuck with nowhere to go.',
    'The <b>order</b> of the decisions matters. The first Yes wins, so a question further down may never get asked.',
    'A <b>test case</b> is a made-up situation plus the ending you expect. Write one for every ending so every path gets tested.'])

g.key_words([
    ('path', 'The route from Start to one ending, following one answer at each decision.', 'Start → School day? Yes → Late start? Yes → 7:30 alarm'),
    ('ending', 'An oval where a path stops. A flowchart can have several.', 'End: Sleep in'),
    ('outcome', 'What happens at the end of a path.', 'The alarm is set for 6:00'),
    ('test case', 'A made-up situation you run through an algorithm, with the ending you expect.', '“It’s Saturday.” Expected: Sleep in'),
])

g.banner('Warm-up — Questions in a Row')
g.question('Think about deciding what to wear outside today. What questions do you ask yourself, and in what order?',
           'First I ask… If the answer is…, then I ask…')

g.banner('Read This First — Decisions in a Row')
g.p('In Lesson 2 your flowchart had one decision, so it had two endings. Most real algorithms ask more than one question. When the answer to one decision is No, the arrow can lead to the <b>next</b> decision instead of an ending.')
g.p('Here is a flowchart for choosing a coat, written out in words. Each letter is a diamond:')
g.table(['Decision', 'If Yes', 'If No'], [
    ['<b>A.</b> Is it raining?', 'End: Wear a raincoat', 'Go to B'],
    ['<b>B.</b> Is it below 40°F?', 'End: Wear a winter coat', 'Go to C'],
    ['<b>C.</b> Is it below 60°F?', 'End: Wear a hoodie', 'End: No coat needed'],
], widths=[40, 30, 30])
g.p('Three decisions, four endings. Each ending has its own path. To check that the flowchart works, you need a <b>test case</b> for every ending: “It’s raining,” “It’s 30°F and dry,” “It’s 50°F and dry,” and “It’s 75°F and dry.”')
g.p('Notice the order. On a rainy 30°F day this flowchart says “raincoat” and never asks about the cold, because A comes first. Sometimes that’s what you want. Sometimes it’s a <b>bug</b>.')
g.callout('THE BIG IDEA', big='More decisions, more paths. Test every ending.')

g.banner('Part 1 — Trace the Alarm Clock')
g.p('A student wrote this flowchart to decide when their alarm should go off:')
g.table(['Decision', 'If Yes', 'If No'], [
    ['<b>A.</b> Is it a school day?', 'Go to B', 'End 1: Sleep in'],
    ['<b>B.</b> Is it a late-start day?', 'End 2: Alarm at 7:30', 'Go to C'],
    ['<b>C.</b> Do I have early practice?', 'End 3: Alarm at 6:00', 'End 4: Alarm at 6:45'],
], widths=[40, 30, 30])
g.number('Trace each test case with your partner. Write the decisions you pass through and the ending.')
q2 = g.q
g.table(['Test case', 'Path (letters and answers)', 'Ending'], [
    ['<i>Example: Saturday</i>', '<i>A: No</i>', '<i>End 1: Sleep in</i>'],
    ['A normal Tuesday, no practice', '', ''],
    ['Wednesday, a late-start day, no practice', '', ''],
    ['Monday, early practice', '', ''],
    ['Thursday, a late-start day <b>and</b> early practice', '', ''],
], widths=[38, 34, 28])
g.question('Look at the Thursday test case. Is that the right alarm time for this student? What would you change in the flowchart to fix it?',
           'On Thursday the flowchart… The problem is… I would change…', lines=3)
g.callout('LOCK IN, THEN CHECK', [
    f'Agree with your partner on Questions {q2} and {g.q} before you check. Then open the Lesson 6 page and click <b>Check: Alarm Clock</b>. Don’t erase your answers. If you missed the Thursday problem, add one sentence to Question {g.q}.'])

g.banner('Part 2 — Draw Your Own')
g.p('Make a flowchart with <b>at least two decisions</b> and <b>at least three endings</b>. Pick one of these, or ask your teacher about your own idea:')
g.table(['Topic', 'Some questions you might ask'], [
    ['<b>What to wear outside</b>', 'Is it raining? Is it cold? Is it windy?'],
    ['<b>After-school snack</b>', 'Am I hungry? Is it close to dinner? Is there fruit?'],
    ['<b>Weekend plan</b>', 'Is my homework done? Is it nice outside? Is a friend free?'],
], widths=[35, 65])
g.steps([
    '<b>Plan first.</b> Write your decisions in order and what happens for each answer. A No can lead to the next decision.',
    '<b>Draw it.</b> Click inside the green box under Question 4 and choose <b>Insert → Drawing → + New</b>. Use ovals for Start and each ending, rectangles for steps, diamonds for decisions and arrows to connect them, like in Lesson 2.',
    '<b>Label every arrow out of a diamond</b> Yes or No with a text box. Then click <b>Save and close</b>.'])
g.question('Add your flowchart here.', 'Insert your drawing in this box.', lines=6)
g.callout('CHECK YOURSELF', checklist=[
    'There are at least two diamonds and at least three ending ovals.',
    'Every diamond has two arrows, labeled Yes and No.',
    'Every path reaches an ending. None stops in the middle.'])

g.banner('Part 3 — Test Every Ending')
g.steps([
    'Count the endings in your flowchart. Write <b>one test case for each ending</b> in the table: a made-up situation and the ending you expect.',
    'Read each situation to your partner. Your partner traces your flowchart without any help from you. Write where they actually ended.',
    'Switch and test your partner’s flowchart.',
    'If any test didn’t match, fix your drawing (click it, then <b>Edit</b>) and test that ending again.'])
g.number('My test cases.')
q5 = g.q
g.table(['Test case (the situation)', 'Expected ending', 'Where my partner ended', 'Match?'], [
    ['', '', '', ''], ['', '', '', ''], ['', '', '', ''], ['', '', '', ''],
], widths=[34, 24, 26, 16])
g.callout('✅ CHECK YOUR ANSWER', [
    f'When Question {q5} is done (not before), open the Lesson 6 page and click <b>Check: Every Ending</b>. Use it to check your own flowchart and tests. If something is missing, fix it and add a note below your table.'])

g.banner('Wrap Up')
g.question('Why does every decision need a path for each answer? Use what would happen in your own flowchart if one arrow were missing.',
           'Every decision needs both paths because… In my flowchart, if the … arrow were missing…', lines=3)

g.callout('HEADS UP', [
    'Next class you start the <b>Help Desk Flowchart</b> project. You will draw a flowchart with at least four decisions and write a test case for every ending, just like today.'])

g.callout('BEFORE YOU FINISH', checklist=[
    'Warm-up: Question 1 lists your questions in order.',
    'Part 1: Question 2 has the path and ending for all four test cases. Question 3 explains the Thursday problem and a fix, and you opened the check.',
    'Part 2: Question 4 has your flowchart with at least two decisions, three endings and every arrow labeled.',
    'Part 3: Question 5 has a test case for every ending, traced by your partner, and you opened the check.',
    'Wrap Up: Question 6 uses your own flowchart.'])

g.callout('DONE EARLY?', [
    'Add one more decision to your flowchart. How many endings does it have now? Write the test case for your new ending below, and have your partner trace it.'])
g.response('My new decision is… Now there are … endings. New test case: … Expected ending: …')

g.build('g6-u2-l6')
