# Grade 6 · Unit 2 · Unit Project: Help Desk Flowchart (3 class meetings). Build: python3 -I g6-u2-project.py
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from guide import Guide, SCREENSHOT, PASTE

g = Guide('Help Desk Flowchart', 6, 2, 'Algorithms and Flowcharts', 0,
          'Can someone fix the problem using only my flowchart?', 'green')
# A project guide, not a lesson: replace the title and subtitle lines.
g.out[1] = g.out[1].replace('— Activity Guide', '— Project Guide')
g.out[2] = g.out[2].replace('Lesson 0', 'Unit Project')

def day(text):
    """A day banner: like a Part banner, in the unit's deep color so each day stands out."""
    g.out.append(f'<table style="width:100%;border-collapse:collapse"><tr><td style="background-color:{g.deep};border:none;padding:8pt 10pt">'
                 f'<p style="font-size:15pt;font-weight:bold;color:#FFFFFF">{text}</p></td></tr></table>')
    g.gap()

g.callout('HOW THIS WORKS', [
    '<b>Your job:</b> pick one common Chromebook problem and draw a <b>troubleshooting flowchart</b> that walks a stuck classmate to a fix. Someone should be able to fix the problem using <b>only your flowchart</b>.',
    'This is your own project, over three class meetings: <b>Day 1</b> plan and draw, <b>Day 2</b> test and fix, <b>Day 3</b> showcase. On Day 2 a classmate tests your flowchart, and you test theirs.',
    'Keep the <b>Unit 2</b> page of bro.dmcsemail.org open in another tab. Your teacher can see this guide while you work. It saves by itself, so there is nothing to turn in.',
    'Stuck? 1) Reread the step. 2) Look back at your Lesson 2 flowchart. 3) Ask a classmate. 4) Raise your hand.'])

g.callout('📌 QUICK REVIEW — study this page for the quiz',
          big='A good troubleshooting flowchart checks the easiest, most likely causes first.',
          lines=['What to know:'], bullets=[
    'A <b>symptom</b> is what you notice is wrong. A <b>cause</b> is the reason it’s happening. One symptom can have several causes.',
    'Each check is a yes-or-no question in a <b>diamond</b>. Every diamond has a Yes path and a No path, and both are labeled.',
    'Put the checks in order: easiest and most likely first. Don’t ask someone to restart before you’ve asked if it’s plugged in.',
    'A <b>test case</b> is one made-up situation you run through the flowchart, with an <b>expected result</b>. Write one for every ending.'])

g.key_words([
    ('troubleshoot', 'Find and fix a problem step by step.', 'Checking the volume, then the headphones, then the app'),
    ('help desk', 'The people who help others fix tech problems.', 'The school’s tech support'),
    ('symptom', 'What you notice is wrong.', '“A video plays, but there’s no sound.”'),
    ('cause', 'The reason a problem is happening.', 'The volume is muted'),
    ('test case', 'A made-up situation you run through an algorithm, with the result you expect.', 'Pretend: the volume is muted. Expected: “Turn the volume up.”'),
])

# ------------------------------------------------------------------ Day 1
day('DAY 1 — Plan and Draw')

g.banner('Read This First — Think Like a Tech')
g.p('When something goes wrong with a computer, help desk techs don’t guess. They follow a plan. First they ask what the <b>symptom</b> is. Then they check the possible <b>causes</b> one at a time, starting with the easiest and most likely. Every check is a yes-or-no question, so a whole plan can be drawn as a flowchart.')
g.p('Here is how a tech might check a printer that won’t print:')
g.table(['Order', 'Check (a yes-or-no question)', 'If the answer shows the problem, the fix is…'], [
    ['1', 'Is the printer turned on?', 'Turn it on.'],
    ['2', 'Is there paper in the tray?', 'Add paper.'],
    ['3', 'Did you pick the right printer when you clicked Print?', 'Pick the right printer and print again.'],
    ['4', 'Still not printing?', 'Ask an adult for help.'],
], widths=[12, 50, 38])
g.p('Notice the order. Checking whether it’s turned on takes two seconds, so it goes first. The last step always sends the person to someone who can help, so <b>no path is a dead end</b>.')
g.callout('THE BIG IDEA', big='Easy and likely checks first. Every path ends with a fix or with help.')

g.banner('Part 1 — Pick Your Problem')
g.p('Choose <b>one</b> problem from the list. Pick one you’ve seen or had yourself. That makes it easier to think of causes.')
g.table(['Problem', 'Symptom: what the person notices'], [
    ['<b>Won’t connect to Wi-Fi</b>', 'Websites don’t load, and the Chromebook says there’s no internet.'],
    ['<b>No sound</b>', 'A video plays, but you can’t hear it.'],
    ['<b>Won’t turn on</b>', 'The screen stays black when you press the power button.'],
    ['<b>Can’t sign in</b>', 'The sign-in screen won’t take your password.'],
    ['<b>Keyboard or trackpad not working</b>', 'Typing or clicking does nothing.'],
    ['<b>A website won’t load</b>', 'Other sites work, but one page keeps spinning or shows an error.'],
], widths=[35, 65])
g.question('Which problem did you pick? Describe the symptom the way a stuck classmate would say it.',
           'My problem is… A stuck classmate would say, “…”')

g.banner('Part 2 — List the Causes')
g.steps([
    'Think of everything that could cause your problem. Try to find at least <b>four</b> causes. Some ideas to think about: is something turned off, unplugged, muted, out of battery, typed wrong, or stuck?',
    'For each cause, write the yes-or-no question someone would ask to check for it, and the fix.',
    'Mark how easy each check is (Easy / Medium / Hard) and how likely the cause is (Likely / Maybe / Rare).'])
g.number('Causes of my problem.')
g.table(['Cause', 'Check (a yes-or-no question)', 'Fix', 'Easy?', 'Likely?'], [
    ['<i>Example (No sound): the volume is muted</i>', '<i>Is the volume turned all the way down or muted?</i>', '<i>Turn the volume up.</i>', '<i>Easy</i>', '<i>Likely</i>'],
    ['', '', '', '', ''], ['', '', '', '', ''], ['', '', '', '', ''], ['', '', '', '', ''], ['', '', '', '', ''],
], size=10, widths=[24, 30, 24, 11, 11])
g.number('Put your checks in order: the easiest and most likely first.')
g.table(['Order', 'Check', 'Why it goes here'], [
    ['1', '', ''], ['2', '', ''], ['3', '', ''], ['4', '', ''],
    ['Last', 'Still not fixed?', 'Every path has to end somewhere: ask your teacher or tech help.'],
], widths=[12, 44, 44])

g.banner('Part 3 — Draw Your Flowchart')
g.p('Draw it the same way you drew the recess flowchart in Lesson 2.')
g.steps([
    '<b>Open the drawing tool.</b> Click inside the green box under Question 4. Choose <b>Insert → Drawing → + New</b>.',
    '<b>Start.</b> Draw an <b>oval</b> (Shape → Shapes → Oval) at the top. Type the symptom, for example <b>Start: No sound</b>.',
    '<b>Checks.</b> Add a <b>diamond</b> for each check, in your order from Question 3, going down the page.',
    '<b>Fixes.</b> Beside each diamond, add a <b>rectangle</b> with the fix. Connect it with an arrow from the diamond.',
    '<b>Endings.</b> After each fix, add an oval: <b>End: Fixed!</b> At the bottom, after your last check, add an oval: <b>End: Ask your teacher or tech help</b>.',
    '<b>Arrows and labels.</b> Use the <b>Arrow</b> tool (the menu next to Line) to connect every shape. Use a <b>Text box</b> to label every arrow out of a diamond <b>Yes</b> or <b>No</b>.',
    '<b>Save it.</b> Click <b>Save and close</b>. To change it later, click the drawing, then <b>Edit</b>.'])
g.question('Add your flowchart here.', 'Insert your drawing in this box.', lines=6)
g.callout('CHECK YOURSELF', checklist=[
    'The Start oval names the symptom.',
    'There are at least four diamonds, in the order from Question 3.',
    'Every diamond has two arrows, labeled Yes and No.',
    'Every fix leads to an ending, and the last No leads to “Ask your teacher or tech help.”',
    'Trace each path with your finger. None of them stops in the middle.'])

# ------------------------------------------------------------------ Day 2
day('DAY 2 — Test and Fix')

g.banner('Part 4 — Write Your Test Cases')
g.p('A <b>test case</b> is a made-up situation. You pretend one cause is the problem, then write which ending the flowchart <b>should</b> reach. Write one test case for <b>every ending</b> of your flowchart, so every path gets tested.')
g.number('My test cases.')
g.table(['Test', 'Pretend this is the cause', 'Expected ending'], [
    ['<i>Example</i>', '<i>The volume is muted</i>', '<i>“Turn the volume up,” then End: Fixed!</i>'],
    ['1', '', ''], ['2', '', ''], ['3', '', ''], ['4', '', ''], ['5', '', ''],
], widths=[12, 44, 44])

g.banner('Part 5 — A Classmate Tests It')
g.steps([
    'Trade with a classmate. You will each test the other’s flowchart.',
    '<b>The tester</b> reads your flowchart out loud, starting at Start, and asks each question exactly as it’s written.',
    '<b>You play the broken Chromebook.</b> Pick a test case from Question 5 and answer each question Yes or No as if that cause were the problem. Don’t tell the tester which cause you picked, and don’t explain anything that isn’t on the flowchart.',
    'Record where the tester ended up and anywhere they got stuck or asked “What does this mean?”',
    'Run every test case. Then switch: you test their flowchart.'])
g.p('Tester’s name: ______________________________')
g.number('Test results.')
g.table(['Test', 'Where the tester ended (actual result)', 'Same as expected?', 'Where they got stuck or confused'], [
    ['1', '', '', ''], ['2', '', '', ''], ['3', '', '', ''], ['4', '', '', ''], ['5', '', '', ''],
], size=10, widths=[10, 36, 16, 38])

g.banner('Part 6 — Fix and Retest')
g.steps([
    'Look at Question 6. Find every test where the actual result didn’t match, or where the tester got stuck.',
    'Fix your flowchart: reword an unclear question, add a missing check, label an arrow, or move a check to a better spot. Click the drawing, then <b>Edit</b>.',
    'Ask your tester to run that test case again.'])
g.question('What did you change, and why? Name the test that showed you the problem.',
           'In Test … the tester… so I changed…', lines=3)
g.question('Retest: what happened when your tester ran that test case again?',
           'This time the tester…')

# ------------------------------------------------------------------ Day 3
day('DAY 3 — Help Desk Showcase')

g.banner('Part 7 — Showcase')
g.steps([
    'Open your guide to your flowchart and leave it on your desk.',
    'Visit at least <b>two</b> classmates’ flowcharts. Pick a symptom you could imagine having and follow their flowchart from Start to an ending.',
    'Visitors: write your name and one specific suggestion in the classmate’s table below their flowchart. Be kind and specific: “Diamond 2 could say <i>which</i> button.”'])
g.number('Visitor feedback (visitors fill this in).')
g.table(['Visitor', 'Did you reach a fix or help?', 'One specific suggestion'], [
    ['', '', ''], ['', '', ''], ['', '', ''],
], widths=[22, 28, 50])

g.banner('Wrap Up')
g.question('Look at your flowchart from Day 1 and your flowchart now. What is the most important change you made because of testing? Why did it make your flowchart better?',
           'The most important change was… It made the flowchart better because…', lines=3)
g.question('A troubleshooting flowchart is an algorithm. How is following your flowchart like a computer following a program? Use the words <b>decision</b>, <b>path</b> and <b>test case</b>.',
           'Following my flowchart is like a program because…', lines=3)

g.callout('BEFORE YOU FINISH', checklist=[
    'Day 1: Question 1 names your problem and symptom. Question 2 lists at least four causes, with a check and a fix for each. Question 3 puts the checks in order.',
    'Day 1: Question 4 has your flowchart, and it passes every Check Yourself item.',
    'Day 2: Question 5 has a test case for every ending. Question 6 has the results for every test and your tester’s name.',
    'Day 2: Questions 7 and 8 explain a change you made and how it retested.',
    'Day 3: Question 9 has feedback from at least two visitors. Questions 10 and 11 are answered.'])

g.callout('DONE EARLY?', [
    'Make your flowchart smarter: after each fix, add a diamond <b>Is it fixed now?</b> If Yes, go to End: Fixed! If No, draw an arrow back to the next check. Then write a test case for a person whose first fix didn’t work.'])
g.response('My new test case: Pretend… Expected ending…', lines=3)

# ------------------------------------------------------------------ Rubric
g.banner('How Your Project Is Graded')
g.p('Your teacher uses this rubric. Each row is worth 4 points, 20 points in all. Use it to check your work before Day 3 ends.', size=10, color='#4A4F5E')
g.table(['', '4 — Excellent', '3 — Good', '2 — Getting there', '1 — Just started'], [
    ['<b>Problem and causes</b><br>Q1–3', 'Clear symptom. Four or more real causes, each with a check and a fix, in a smart order.', 'Clear symptom. Four causes with checks and fixes, in a sensible order.', 'Two or three causes, or checks out of order.', 'One cause, or no checks or fixes.'],
    ['<b>Flowchart</b><br>Q4', 'Every shape is correct. Every arrow out of a diamond is labeled. Every path reaches an ending.', 'Shapes are correct. One label or ending is missing.', 'Several missing labels, or a path that stops in the middle.', 'Not a flowchart yet, or no decisions.'],
    ['<b>Precise steps</b>', 'A classmate can follow every check and fix with no help.', 'One step is unclear.', 'Several steps are unclear or need you to explain them.', 'A classmate can’t follow it.'],
    ['<b>Testing</b><br>Q5–6', 'A test case for every ending, all run, with actual results and notes.', 'A test case for most endings, run and recorded.', 'One or two test cases, or results missing.', 'No test cases run.'],
    ['<b>Fix and reflect</b><br>Q7–11', 'A real change based on testing, retested. Reflection uses decision, path and test case correctly.', 'A change based on testing. Reflection answers both questions.', 'A change with no reason, or reflection is missing a question.', 'No change or reflection.'],
], size=9, widths=[16, 21, 21, 21, 21])

g.build('g6-u2-project')
