# Grade 8 · Unit 1 · Unit Project: Function Library (Lessons 9, 10, 11, 12 and 14). Build: python3 -I g8-u1-project.py
# Built 2026-12-19 in the new-rules style (g8-guide-writing.md): one idea per day, pictures of the blocks,
# a worked example before each table, an "If it didn't work" box each day, Builder/Reader jobs.
# Requirements and rubric: 8th_CS/Planning/g8-u1-project-function-library.md.
# Pictures: g8-l10-row-function, g8-l10-demo, g8-l12-credit, mb-function-param, mb-call-param (bro/img/blocks).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from guide import Guide, SHARE, SCREENSHOT, PASTE, cap

g = Guide('Function Library', 8, 1, 'Code Studio', 0,
          'Can another pair use our functions without asking us a single question?', 'blue', ai=True)
# A project guide, not a lesson: replace the title and subtitle lines.
g.out[1] = g.out[1].replace('— Activity Guide', '— Project Guide')
g.out[2] = g.out[2].replace('Lesson 0', 'Unit Project (Lessons 9 to 14)')

EX = ('#FFFFFF', '#8A8F99')  # gray "done for you" cells


def day(text):
    """A day banner: like a Part banner, in the unit's deep color so each day stands out."""
    g.out.append(f'<table style="width:100%;border-collapse:collapse"><tr><td style="background-color:{g.deep};border:none;padding:8pt 10pt">'
                 f'<p style="font-size:15pt;font-weight:bold;color:#FFFFFF">{text}</p></td></tr></table>')
    g.gap()


g.callout('TODAY YOU WILL', bullets=[
    'Build a small <b>library</b> of 3 or 4 micro:bit functions with your partner.',
    'Test it, explain it with comments, and trade it with another pair.',
    'Use this same guide every project day. Your work stays here.'])

g.callout('HOW THIS WORKS', [
    'This project takes five class meetings: <b>Day 1</b> plan (Lesson 9), <b>Day 2</b> build (Lesson 10), <b>Day 3</b> test (Lesson 11), <b>Day 4</b> swap and credit (Lesson 12) and <b>Day 5</b> showcase (Lesson 14). Do only that day’s part each class.',
    'Work with your partner. Your pair makes <b>one library</b> together, and each of you types your own answers in your own guide.',
    'You have two jobs. The <b>Builder</b> places the blocks on their Chromebook. The <b>Reader</b> reads each step out loud and checks every block against the picture. Switch jobs each day. You share one micro:bit.',
    'Keep the lesson page of bro.dmcsemail.org open in another tab. The rubric at the end of this guide shows how your project is graded.',
    'Stuck? First try the <b>If it didn’t work</b> box. Then ask your partner, then the <b>Code Coach</b> Gem (link on the lesson page). Then raise your hand.'])

g.callout('📌 QUICK REVIEW — study this page for the quiz',
          big='A good function does one job, has a clear name, and has a comment that tells anyone how to use it.',
          lines=['What to know:'], bullets=[
    'A <b>library</b> is a set of functions on one theme that other programmers can use.',
    'A <b>comment</b> is a note in the program for people, not the micro:bit. It says what a function does and what its parameters mean.',
    'A <b>test case</b> is one call with the result you <b>expect</b>. You run it and write the <b>actual</b> result. An <b>edge case</b> tests the very edge, like 0, 4 or a number that is too big.',
    'When you use someone else’s code, you give them <b>credit</b> by name.'])

g.key_words([
    ('library', 'A set of functions on one theme that other programmers can use.', 'A Shapes library with row(y) and box()'),
    ('comment', 'A note in the program for people to read. The micro:bit skips it.', '“row: lights row y. y is 0 to 4.”'),
    ('test case', 'One call with the result you expect, then the result you actually got.', 'row(2): expect the middle row'),
    ('edge case', 'A test at the very edge of what the function allows.', 'row(0), row(4) or row(7)'),
    ('credit', 'Naming the people whose work you used.', '“Uses the Emoji library by Ana and Ben”'),
])

# ------------------------------------------------------------------ Day 1
day('DAY 1 (Lesson 9) — Plan the Library')

g.banner('Read This First — What Is a Library?')
g.p('In Lessons 7 and 8 you made functions. A <b>library</b> is a few functions that go together, like a toolbox. A Shapes library might draw a row, a column and a box. Another programmer can use your library without knowing how each function works inside. They only need to know its <b>name</b>, its <b>parameters</b> and what it <b>does</b>.')
g.p('Your library needs:')
g.table(['Rule', 'What it means'], [
    ['<b>3 or 4 functions</b>', 'All on one theme.'],
    ['<b>Parameters</b>', 'At least 2 functions take a parameter. At least 1 takes two parameters.'],
    ['<b>A loop and a condition</b>', 'Somewhere in the library, use a loop (for or repeat) and an if block.'],
], widths=[30, 70])
g.p('Theme ideas: <b>Shapes</b> (rows, columns, boxes), <b>Animations</b> (blink, slide, spin), <b>Scoreboard</b> (show a score, flash the winner), <b>Emoji</b> (faces for different moods), <b>Patterns</b> (border, checkerboard, stripes). You can pick your own theme too.')
g.callout('WORKED EXAMPLE', [
    'Here is one row of a plan for a <b>Shapes</b> library. The name says what it does. The parameter says what can change. The example call shows how to use it.'])
g.table(['Function name', 'Parameters', 'What it does', 'Example call'], [
    ['<i>row</i>', '<i>y (0 to 4)</i>', '<i>Lights every LED in row y.</i>', '<i>row(2) lights the middle row.</i>'],
], widths=[20, 20, 35, 25], fills={(0, 0): EX, (0, 1): EX, (0, 2): EX, (0, 3): EX})
g.callout('THE BIG IDEA', big='Plan first. A clear name and a clear example call make a function easy for anyone to use.')

g.question('What is your library’s theme, and who is your partner? Why did you pick this theme?',
           'Our theme is… My partner is… We picked it because…')
g.number('Plan your library. Fill in one row for each function. Row 1 is the Shapes example.')
q_plan = g.q
g.table(['Function name', 'Parameters', 'What it does', 'Example call'], [
    ['<i>row</i>', '<i>y (0 to 4)</i>', '<i>Lights every LED in row y.</i>', '<i>row(2) lights the middle row.</i>'],
    ['', '', '', ''], ['', '', '', ''], ['', '', '', ''], ['', '', '', ''],
], widths=[20, 20, 35, 25], fills={(0, 0): EX, (0, 1): EX, (0, 2): EX, (0, 3): EX})
g.p('<b>Pseudocode</b> is a plan written in plain words, one step per line, before you build. Here is pseudocode for row:')
g.table(None, [['<span style="font-family:Courier New">function row(y)<br>&nbsp;&nbsp;&nbsp;&nbsp;for x from 0 to 4<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;plot x [x] y [y]</span>']])
g.question('Write pseudocode for your function with <b>two</b> parameters.',
           'function …(…, …)<br>&nbsp;&nbsp;&nbsp;&nbsp;…', lines=4)
g.callout('CHECK YOURSELF', checklist=[
    'Your plan has 3 or 4 functions, all on one theme.',
    'At least 2 functions take a parameter, and at least 1 takes two.',
    'Somewhere in the plan there is a loop and an if block.',
    'Show your plan to your teacher before Day 2.'])
g.callout('IF IT DIDN’T WORK', bullets=[
    '<b>Can’t think of functions?</b> Pick a theme, then ask: what are three pictures or moves I’d want to show? Each one is a function.',
    '<b>No parameter ideas?</b> Ask what someone might want to change each time: which row, how many blinks, how fast, which face.',
    '<b>No condition yet?</b> An if can choose: if the score is more than 9, show a star instead of the number.'])

# ------------------------------------------------------------------ Day 2
day('DAY 2 (Lesson 10) — Build It')

g.banner('Read This First — Build, Test, Comment')
g.p('Build <b>one function at a time</b>. Test it right away. Then add a <b>comment</b> that tells another pair how to use it. Here is the row function from the plan, built:')
g.img('g8-l10-row-function', 260)
g.p('The little speech-bubble icon on the function block is a <b>comment</b>. Click it to open it. This one says: <i>row: lights the whole row y. y is 0 (top) to 4 (bottom). Example: row(2)</i>. A good comment says what the function does, what each parameter means and gives an example call.')
g.callout('THE BIG IDEA', big='Build one function, test it, comment it. Then build the next one.')

g.steps([
    'Go to <b>makecode.microbit.org</b>. The Builder clicks <b>New Project</b> and names it with your theme, like <b>Shapes Library</b>.',
    'Click <b>Advanced</b>, then <b>Functions</b>, then <b>Make a Function…</b>.',
    'Type your first function’s name from Question 2. To add a parameter, click <b>Number</b> and type the parameter’s name. Click <b>Done</b>.'])
g.img('mb-function-param', 200)
g.steps([
    'Build the blocks inside the function. Drag the round parameter block (like <b>y</b>) from the top of the function into the blanks that should change.',
    'To test it, drag a <b>call</b> block from <b>Functions</b> into <b>on start</b> or a button event. Type an example call’s number into it.',
    'Watch the simulator. Does it do what your plan says? If not, use the bug routine: predict, run, compare, change one thing, retest.',
    'Add a comment: right-click the function block and choose <b>Add Comment</b>. Type what it does, what each parameter means and an example call.',
    'Repeat Steps 2 to 7 for each function in your plan.'], start=4)
g.img('mb-call-param', 180)
g.p('Last, make a <b>demo</b>: button events or on start that call <b>every</b> function, so anyone can see the whole library. Here is a demo for row:')
g.img('g8-l10-demo', 360)
g.steps([
    'Build your demo. Test it in the simulator, then download it to your micro:bit.',
    f'{cap(SHARE)}. Paste it under Question 4.',
    f'{cap(SCREENSHOT)}. Click in the screenshot row under Question 4 and {PASTE}.'], start=9)
g.number('Our library.')
g.table(None, [
    ['<b>Share link</b>', ''],
    ['<b>Screenshot of my blocks</b>', ''],
    ['<b>Functions we built</b>', ''],
], widths=[35, 65])
g.question('Name one bug you found while building and how you fixed it. Use the bug routine words: what you expected, what happened, what you changed.',
           'In the … function, we expected… but… We changed…', lines=3)
g.callout('IF IT DIDN’T WORK', bullets=[
    '<b>The function does nothing?</b> It only runs when something calls it. Check that a <b>call</b> block is in on start or a button event.',
    '<b>The parameter is ignored?</b> Drag the round parameter block from the top of the function into the blank. Typing the letter doesn’t work.',
    '<b>Can’t find the call block?</b> Click <b>Advanced</b>, then <b>Functions</b>. Each function you make gets its own call block there.'])

# ------------------------------------------------------------------ Day 3
day('DAY 3 (Lesson 11) — Test It')

g.banner('Read This First — Test Cases and Edge Cases')
g.p('A function might work for the number you tried and fail for another. A <b>test case</b> is one call, the result you <b>expect</b>, and the <b>actual</b> result. If they match, it passes.')
g.p('An <b>edge case</b> tests the very edge. For row, the edges are 0 (top) and 4 (bottom). A number that is too big, like 7, is an edge case too. What should happen then? Nothing should light, and the program shouldn’t crash.')
g.callout('WORKED EXAMPLE', [
    'Three test cases for row. The third is an edge case.'])
g.table(['Function', 'Call', 'Expected', 'Actual', 'Pass?'], [
    ['<i>row</i>', '<i>row(2)</i>', '<i>Middle row lights</i>', '<i>Middle row lit</i>', '<i>Yes</i>'],
    ['<i>row</i>', '<i>row(0)</i>', '<i>Top row lights</i>', '<i>Top row lit</i>', '<i>Yes</i>'],
    ['<i>row</i>', '<i>row(7)</i>', '<i>Nothing lights</i>', '<i>Nothing lit</i>', '<i>Yes</i>'],
], size=10, widths=[16, 16, 26, 26, 16])
g.callout('THE BIG IDEA', big='Write what you expect before you run it. Test the edges, not only the easy middle.')

g.steps([
    'For each function, write <b>3 test cases</b> in Question 6. At least one must be an edge case. Fill in Call and Expected first.',
    'Put the call in on start. Run it in the simulator, then on the micro:bit. Write what actually happened.',
    'Mark Pass? Yes if Actual matches Expected.'])
g.number('Our test table. Fill in Function, Call and Expected <b>before</b> you run each test.')
q_test = g.q
g.table(['Function', 'Call', 'Expected', 'Actual', 'Pass?'],
        [['', '', '', '', ''] for _ in range(12)], size=10, widths=[16, 16, 26, 26, 16])
g.question('Did any test fail? Say what you changed and what happened when you ran it again. If every test passed, say which edge case you were most worried about and why.',
           'The test … failed because… We changed… When we retested…', lines=3)
g.callout('IF IT DIDN’T WORK', bullets=[
    '<b>Old LEDs stay on between tests?</b> Put <b>clear screen</b> before each call.',
    '<b>Too fast to see?</b> Add a <b>pause (ms) 1000</b> between calls.',
    '<b>Not sure what to expect for a too-big number?</b> Try it, then decide if that’s OK. If not, add an if so it only runs for 0 to 4.'])

# ------------------------------------------------------------------ Day 4
day('DAY 4 (Lesson 12) — Swap and Credit')

g.banner('Read This First — Using Someone Else’s Library')
g.p('Real programmers use code that other people wrote all the time. Two rules: use it the way the <b>comments</b> say, and give the authors <b>credit</b>. A credit line is a comment at the top of your program:')
g.img('g8-l12-credit', 330)
g.p('The comment on <b>on button A pressed</b> says: <i>Uses the Shapes library by Ana and Ben</i>.')
g.callout('THE BIG IDEA', big='Use other people’s code the way they explain it, and always give them credit by name.')

g.steps([
    'Trade share links with another pair. Your teacher tells you which pair.',
    'Open their link. Click <b>Edit Code</b>. This makes your own copy. Their project doesn’t change.',
    'Read only their <b>comments</b>. Don’t ask them questions yet.',
    'Build a <b>new</b> program that uses at least two of their functions. Make it different from their demo.',
    'Add a credit comment: right-click your first event block, choose <b>Add Comment</b>, and type <b>Uses the … library by … and …</b>.',
    'Test it on the micro:bit.',
    f'{cap(SHARE)}. Paste it under Question 8.'])
g.number('Our swap program.')
g.table(None, [
    ['<b>Whose library we used</b>', ''],
    ['<b>Share link to our new program</b>', ''],
    ['<b>What our program does</b>', ''],
    ['<b>Our credit line, word for word</b>', ''],
], widths=[35, 65])
g.question('Give the other pair one piece of feedback on their comments. Was one easy to use from the comment alone? Was one confusing?',
           'Your comment for … was easy / confusing because… One idea:…', lines=3)
g.callout('IF IT DIDN’T WORK', bullets=[
    '<b>Their functions aren’t in your drawer?</b> Make sure you clicked <b>Edit Code</b> on their link. Their functions are under Advanced › Functions.',
    '<b>A function doesn’t do what its comment says?</b> That’s useful feedback. Write it in Question 9.',
    '<b>Can’t add a comment?</b> Right-click the block itself, not the empty space.'])

# ------------------------------------------------------------------ Day 5
day('DAY 5 (Lesson 14) — Showcase')

g.banner('Read This First — Show What You Built')
g.p('Today you <b>demo</b> your library: you show it working and explain it. Visitors try your demo and read your comments.')
g.steps([
    'Get your demo ready on the micro:bit and open your blocks on the Chromebook.',
    'Be ready to show three things: your demo calling every function, your test table (Question 6) and one bug you fixed.',
    'Visit at least two other pairs. Try their demo and read one of their comments.',
    'Read the feedback the other pair gave you on Day 4 and fix one comment if it helps.'])
g.number('Feedback from visitors (visitors fill this in).')
g.table(['Visitor', 'One thing that worked well', 'One idea to make it better'], [
    ['', '', ''], ['', '', ''],
], widths=[22, 39, 39])

g.banner('Wrap Up')
g.question('<b>Your own answer, not your partner’s.</b> What did <b>you</b> build or fix in this library? Name one design choice you made (a name, a parameter or a comment) and why. What would you change if you had one more day?',
           'I built… One choice I made was… because… If I had one more day, I would…', lines=4)

g.callout('BEFORE YOU FINISH', checklist=[  # the milestone checklist
    'Day 1: Questions 1 to 3 have your theme, a plan for 3 or 4 functions and pseudocode. Your teacher saw your plan.',
    'Day 2: Question 4 has your share link, screenshot and function list. Every function has a comment. Question 5 names a bug you fixed.',
    'Day 3: Question 6 has 3 test cases for each function, with an edge case. Question 7 is answered.',
    'Day 4: Question 8 has your swap program and credit line. Question 9 has feedback for the other pair.',
    'Day 5: Question 10 has visitor feedback. Question 11 is your own reflection.'])

g.callout('DONE EARLY?', [
    'Pick one. Write what you did below.',
    '<b>A.</b> Add a fifth function that <b>calls</b> one of your other functions, like box() calling row() twice.',
    '<b>B.</b> Open the <b>Code Coach</b> Gem. Type: <i>Here is my function comment: [paste it]. Ask me two questions a new user might have, then tell me what my comment is missing.</i> Improve the comment.'])
g.response('I picked… What happened…')

# ------------------------------------------------------------------ Rubric
g.banner('How Your Project Is Graded')
g.p('Your teacher uses this rubric. Each row is worth 4 points, 24 points in all. Check your work against it before Day 5 ends.', size=10, color='#4A4F5E')
g.table(['', '4 — Exceeds', '3 — Meets', '2 — Approaching', '1 — Beginning'], [
    ['<b>Functions and parameters</b>', '4 functions. Parameters change the output in useful ways. One function calls another.', '3 or 4 working functions. 2 or more take parameters, one takes two.', 'Functions work, but only one takes a parameter.', 'Repeated code instead of functions, or it doesn’t run.'],
    ['<b>Loops and conditions</b>', 'A nested loop or a condition with and/or, where it fits.', 'A loop and a condition used correctly.', 'Used, but with a bug.', 'Missing.'],
    ['<b>Testing</b><br>Q6–7', '3 or more cases per function, edge cases chosen on purpose, every failure fixed and retested.', '3 cases per function with an edge case. Failures fixed.', 'Some functions tested, no edge cases.', 'No test table.'],
    ['<b>Comments</b>', 'Another pair used the library from the comments alone, with no questions.', 'Every function has a clear comment with an example call.', 'Some comments, or unclear ones.', 'No comments.'],
    ['<b>Swap and credit</b><br>Q8–9', 'The swap program builds something new, and the credit is specific.', 'The swap program works and credits the other pair.', 'Uses the library, but the credit is missing or vague.', 'No swap program.'],
    ['<b>Your reflection</b><br>Q11', 'Explains one design choice and one bug, with evidence.', 'Explains what you built and one thing you’d change.', 'Short and general.', 'Missing.'],
], size=9, widths=[16, 21, 21, 21, 21])

g.build('g8-u1-project')
