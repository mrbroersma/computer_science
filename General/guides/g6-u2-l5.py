# Grade 6 · Unit 2 · Lesson 5: Plan Like a Programmer. Build: python3 -I g6-u2-l5.py
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from guide import Guide

g = Guide('Plan Like a Programmer', 6, 2, 'Algorithms and Flowcharts', 5,
          'How do programmers plan before they code?', 'green')

CODE = 'font-family:Courier New;'
def code(lines):
    """Pseudocode in a light box, one line per paragraph, indented with spaces."""
    body = ''.join(f'<p style="{CODE}font-size:11pt">{l.replace(" ", "&nbsp;")}</p>' for l in lines)
    g.out.append('<table style="width:100%;border-collapse:collapse"><tr><td style="background-color:#F5F6F8;'
                 f'border:1pt solid #C9CDD6;padding:8pt 10pt">{body}</td></tr></table>')
    g.gap()

g.callout('HOW THIS WORKS', [
    'You and your partner work through this guide in order. Keep the <b>Lesson 5</b> page of cs.dmcsemail.org open in another tab. It tells you when to check your answers.',
    'Partner A reads each step out loud. Switch readers at the start of each Part. Each of you types your own answers in your own copy of this guide.',
    'Your teacher can see this guide while you work. It saves by itself, so there is nothing to turn in.',
    'Stuck? 1) Reread the step. 2) Ask your partner. 3) Check the Lesson 5 page. 4) Raise your hand.'])

g.callout('📌 QUICK REVIEW — study this page for the quiz',
          big='Pseudocode is a plan for a program, written in plain words.',
          lines=['What to know:'], bullets=[
    '<b>Pseudocode</b> describes an algorithm step by step using a few keywords. It isn’t a real programming language, so any person can read it.',
    'It can show all three things you have learned: steps in a <b>sequence</b>, a loop (<b>REPEAT</b>) and a decision (<b>IF … ELSE</b>).',
    'An <b>input</b> is information that goes into an algorithm. An <b>output</b> is what comes out.',
    'To <b>trace</b> pseudocode, pick an input and follow it one line at a time to see what comes out.'])

g.key_words([
    ('pseudocode', 'A plan for a program written in plain words and a few keywords.', 'IF it is raining THEN take an umbrella'),
    ('input', 'Information that goes into an algorithm.', 'A person’s age'),
    ('output', 'What an algorithm gives back or shows.', '“Ticket: $3”'),
    ('trace', 'Follow an algorithm one line at a time with a sample input.', 'Age 8 → under 12? Yes → “Ticket: $3”'),
])

g.banner('Warm-up — What Goes In, What Comes Out')
g.question('Think about a vending machine. What do you put into it? What comes out? What does the machine have to decide?',
           'I put in… Out comes… The machine decides…')

g.banner('Read This First — Pseudocode')
g.p('Before programmers write real code, they often plan in <b>pseudocode</b>. It uses plain words plus a few keywords, so a partner can read it and spot problems before any code exists.')
g.table(['Keyword', 'What it does', 'Example'], [
    ['<b>INPUT</b>', 'Gets information', 'INPUT the temperature'],
    ['<b>OUTPUT</b>', 'Shows or gives back a result', 'OUTPUT “Indoor recess”'],
    ['<b>REPEAT n TIMES … END REPEAT</b>', 'A loop: does the steps inside n times', 'REPEAT 3 TIMES … END REPEAT'],
    ['<b>IF … THEN … ELSE … END IF</b>', 'A decision: one path for yes, another for no', 'IF it is raining THEN … ELSE … END IF'],
], widths=[32, 34, 34])
g.p('Steps inside a loop or a decision are indented so you can see where they belong. Here is pseudocode for watering three plants:')
code(['REPEAT 3 TIMES',
      '    IF the soil is dry THEN',
      '        water the plant',
      '    ELSE',
      '        skip it',
      '    END IF',
      '    move to the next plant',
      'END REPEAT'])
g.callout('THE BIG IDEA', big='Plan it in words first. Then code it.')

g.banner('Part 1 — Trace the Ticket Booth')
g.p('A movie theater uses this pseudocode to print tickets.')
code(['INPUT the person’s age',
      'IF the age is under 12 THEN',
      '    OUTPUT “Ticket: $3”',
      'ELSE',
      '    OUTPUT “Ticket: $5”',
      'END IF'])
g.q += 1
g.p(f'<b>{g.q}.</b> Trace the pseudocode for each input. Write the output.')
q2 = g.q
g.table(['Input (age)', 'Is the age under 12?', 'Output'], [
    ['8', '', ''], ['12', '', ''], ['30', '', ''],
], widths=[30, 35, 35])
g.callout('LOCK IN, THEN CHECK', [
    f'Agree with your partner on every output before you check. Then open the Lesson 5 page and click <b>Check: Ticket Booth</b>. Don’t erase your answers. Watch the age 12 row closely.'])

g.banner('Part 2 — Pack the Backpack')
g.p('Here are a student’s directions for packing a backpack, written as one paragraph:')
g.p('<i>“First check your planner. Then put each of your 3 homework folders in your bag, one at a time. If it’s a gym day, pack your gym shoes. If it isn’t, skip them. Last, zip the bag.”</i>')
g.steps([
    'With your partner, find the loop in these directions. What repeats, and how many times?',
    'Find the decision. What is the yes-or-no question?',
    'On your own, rewrite the directions as pseudocode in the box. Use REPEAT, IF … ELSE and indenting.'])
g.question('Write the backpack directions as pseudocode.',
           'check the planner… REPEAT … TIMES …', lines=8)
g.callout('✅ CHECK YOUR ANSWER', [
    f'When Question {g.q} is done (not before), open the Lesson 5 page and click <b>Check: Backpack Pseudocode</b>. Yours doesn’t have to match word for word. Check that it has the same loop, the same decision, and the steps in the same order.'])

g.banner('Part 3 — Decisions in a Real Game')
g.p('Back to <b>Blockly Games Maze</b>. The later levels add decision blocks: <b>if path ahead</b> and <b>if … else</b>. These are the same IF … ELSE decisions you just wrote in pseudocode.')
g.steps([
    'Go to <b>blockly.games/maze</b>. Start at the first level you haven’t solved yet and keep going. Levels 6 to 9 use decisions.',
    'Before you build each level, say your plan out loud to your partner: “Repeat until the goal. If there’s a path to the left, turn left…”',
    'When you solve your highest level, take a screenshot of your blocks (<b>Ctrl + Shift + Show windows</b>) and paste it under Question 4.',
    'Write that solution as pseudocode in Question 4. Then trade with your partner: trace their pseudocode in their maze. Does it reach the goal?'])
g.q += 1
g.p(f'<b>{g.q}.</b> My best Blockly Maze level.')
g.table(None, [
    ['<b>Highest level I solved</b>', ''],
    ['<b>Screenshot of my blocks</b>', ''],
    ['<b>The same solution as pseudocode</b>', ''],
], widths=[35, 65])
g.question('Your partner traced your pseudocode. Did it reach the goal? What was unclear, and how did you fix it?',
           'When my partner traced it… The unclear part was… I changed…')

g.banner('Wrap Up')
g.question('Why do programmers write pseudocode before they write real code? Use something from today in your answer.',
           'Programmers plan first because… Today, …', lines=3)

g.callout('HEADS UP', [
    'Quiz 1 covers Lessons 1 to 5: algorithms, flowcharts, decomposing, loops and pseudocode. Study the Quick Review and Key Words at the top of each guide.'])

g.callout('BEFORE YOU FINISH', checklist=[
    'Warm-up: Question 1 names an input, an output and a decision.',
    'Part 1: Question 2 has all three outputs, checked.',
    'Part 2: Question 3 has backpack pseudocode with a REPEAT and an IF … ELSE, checked.',
    'Part 3: Question 4 has your highest Blockly Maze level, a screenshot and the same solution as pseudocode. Question 5 explains what your partner found.',
    'Wrap Up: Question 6 uses something from today.'])

g.callout('DONE EARLY?', [
    'Try level 10 of Blockly Games Maze. It’s the hardest one. Hint: think about which direction to check first. Write the pseudocode for your solution below, even if it isn’t finished yet.'])
g.response('Level 10 plan: REPEAT UNTIL the goal…', lines=4)

g.build('g6-u2-l5')
