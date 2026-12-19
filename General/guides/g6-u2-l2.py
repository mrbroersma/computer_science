# Grade 6 · Unit 2 · Lesson 2: Draw the Decision. Build: python3 -I g6-u2-l2.py
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from guide import Guide

g = Guide('Draw the Decision', 6, 2, 'Algorithms and Flowcharts', 2,
          'How can a diagram show a choice in an algorithm?', 'green')

g.callout('HOW THIS WORKS', [
    'You and your partner work through this guide in order. Keep the <b>Lesson 2</b> page of bro.dmcsemail.org open in another tab. It tells you when to check your answers.',
    'Partner A reads each step out loud. Switch readers at the start of each Part. Each of you makes your own flowchart and types your own answers in your own copy of this guide.',
    'Your teacher can see this guide while you work. It saves by itself, so there is nothing to turn in.',
    'Stuck? 1) Reread the step. 2) Ask your partner. 3) Check the Lesson 2 page. 4) Raise your hand.'])

g.callout('📌 QUICK REVIEW — study this page for the quiz',
          big='A flowchart shows every path an algorithm can take.',
          lines=['What to know:'], bullets=[
    'A <b>flowchart</b> uses shapes and arrows to show the steps of an algorithm.',
    'Ovals are <b>Start</b> and <b>End</b>. Rectangles are steps. A diamond is a <b>decision</b>, a yes-or-no question.',
    'Every decision has two <b>branches</b>, one for Yes and one for No. Label both arrows.',
    'To <b>trace</b> a flowchart, follow the arrows one step at a time. Every path should reach End.'])

g.key_words([
    ('flowchart', 'A diagram that uses shapes and arrows to show the steps of an algorithm.', 'A diagram for choosing a recess activity'),
    ('decision', 'A yes-or-no question that decides what happens next. Drawn as a diamond.', '“Is it raining?”'),
    ('branch', 'A path that leaves a decision. Each one is labeled Yes or No.', 'The Yes arrow leads to “Play board games”'),
    ('condition', 'The thing a decision checks. It is either true or false.', '“It is raining” is true or false today'),
    ('trace', 'Follow the arrows one step at a time to see where a path leads.', 'Start → Is it raining? → No → Play soccer → End'),
])

g.banner('Warm-up — Rainy Day, Dry Day')
g.question('What could you do at recess on a rainy day? What could you do on a dry day?',
           'On a rainy day I could… On a dry day I could…')

g.banner('Read This First — Shapes With Jobs')
g.p('In Lesson 1, your route was a list of steps that always ran in the same order. Real algorithms often have to <b>choose</b>. A flowchart shows those choices. Each shape has one job:')
g.table(['Shape', 'Job', 'Example'], [
    ['<b>Oval</b>', 'Start or End', 'Start'],
    ['<b>Rectangle</b>', 'A step to do', 'Play board games'],
    ['<b>Diamond</b>', 'A decision: a yes-or-no question', 'Is it raining?'],
    ['<b>Arrow</b>', 'Shows which step comes next', 'Diamond → Yes → Play board games'],
], widths=[20, 40, 40])
g.p('For example, “Is the library open?” could lead to “Choose a book” on the Yes path and “Come back later” on the No path. The label on each arrow tells the reader which way to go.')
g.callout('THE BIG IDEA', big='A decision splits one path into two. Label both.')

g.banner('Part 1 — Draw the Recess Decision')
g.p('Build your recess flowchart in this guide. Use the two activities from Question 1.')
g.steps([
    '<b>Open the drawing tool.</b> The drawing window will cover this guide, so Steps 2 to 6 are also on the Lesson 2 page. Open that page in another tab first, and switch to it when you need the next step. Then click inside the green box under Question 2. Choose <b>Insert → Drawing → + New</b>.',
    '<b>Add Start and End.</b> Click the <b>Shape</b> tool, then <b>Shapes → Oval</b>. Drag on the canvas to draw an oval. Double-click inside it and type <b>Start</b>. Add another oval labeled <b>End</b> near the bottom.',
    '<b>Add the decision and two activities.</b> Choose <b>Shape → Shapes → Diamond</b> and place it below Start. Type <b>Is it raining?</b> Add two rectangles below the diamond, side by side. Type your rainy-day activity in one and your dry-day activity in the other.',
    '<b>Connect the shapes.</b> Open the menu next to the <b>Line</b> tool and choose <b>Arrow</b>. Drag from Start to the diamond, from the diamond to each activity, and from each activity to End.',
    '<b>Label the branches.</b> Click the <b>Text box</b> tool and draw a small box beside each arrow leaving the diamond. Type <b>Yes</b> beside the arrow to your rainy-day activity and <b>No</b> beside the other one.',
    '<b>Save it.</b> Click <b>Save and close</b>. Your drawing appears in the box. To change it later, click the drawing, then <b>Edit</b>.'])
g.question('Add your flowchart here.', 'Insert your drawing in this box.', lines=4)
g.callout('CHECK YOURSELF', checklist=[
    'Your flowchart has one Start and one End.',
    'Both arrows out of the diamond have a label, Yes or No.',
    'Each path leads to an activity and then to End.'])

g.banner('Part 2 — Test Both Paths')
g.steps([
    'Tell your partner, “It’s raining today.” Your partner traces your flowchart from Start to End without any help from you. Watch where they end up.',
    'Now tell them, “It’s a dry, sunny day.” Your partner traces it again.',
    'Switch and trace your partner’s flowchart.',
    'If a step confused your partner, fix your drawing and have them trace that path again.'])
g.q += 1
g.p(f'<b>{g.q}.</b> Record your test.')
q3 = g.q
g.table(['Test', 'Where my partner ended up', 'Did it match what I planned?'], [
    ['<b>Raining (Yes)</b>', '', ''],
    ['<b>Dry (No)</b>', '', ''],
    ['<b>What I changed or confirmed</b>', '', ''],
], widths=[30, 40, 30])
g.callout('✅ CHECK YOUR ANSWER', [
    f'When Question {q3} is done (not before), open the Lesson 2 page and click <b>Check: Decision Paths</b>. Don’t erase your answer. If your flowchart is missing something, fix it and add a note to Question {q3}.'])

g.banner('Wrap Up')
g.question('Why do the arrows out of the diamond need labels? Use one path from your flowchart in your answer.',
           'When the answer is…, the label tells the reader to…', lines=3)

g.callout('BEFORE YOU FINISH', checklist=[
    'Warm-up: Question 1 has a rainy-day and a dry-day activity.',
    'Part 1: Question 2 has your flowchart with Start, End, a diamond and two labeled paths.',
    'Part 2: Question 3 shows where each test ended up and what you changed, and you opened the check.',
    'Wrap Up: Question 4 uses one path from your flowchart.'])

g.callout('DONE EARLY?', [
    'Add a second decision to your No path, such as <b>Is the field open?</b> Give each new branch an activity and a label. Then have your partner trace all three paths. Describe your new paths below.'])
g.response('My new decision is… If Yes… If No…')

g.build('g6-u2-l2')
