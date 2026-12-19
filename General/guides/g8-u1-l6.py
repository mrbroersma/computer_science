# Grade 8 · Unit 1 · Lesson 6: Find the Bug. Build: python3 -I g8-u1-l6.py
# Written 2026-12-19 in the new Grade 8 shape (8th_CS/Planning/g8-guide-writing.md): two Parts, a picture of every
# program, an "If it didn't work" box per Part, Builder/Reader jobs, checks end with the fix step.
# Part 1 = the debugging routine on Bug 1 (off-by-one). Part 2 = Bugs 2 and 3 (wrong condition, block in the
# wrong place) in a bug log, with Debug mode on Bug 3. Pictures: bro/img/blocks/g8-l6-bug1..3.png.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from guide import Guide, SHARE, SCREENSHOT, PASTE, cap

g = Guide('Find the Bug', 8, 1, 'Code Studio', 6,
          'How do programmers find a mistake they can’t see?', 'blue', ai=True)

EX = ('#FFFFFF', '#8A8F99')  # gray "done for you" cells

g.callout('TODAY YOU WILL', bullets=[
    'Learn a 5-step routine for finding bugs.',
    'Build three broken programs and fix each one.',
    'Write what you found in a bug log.'])

g.callout('HOW THIS WORKS', [
    'Work with your partner, in order. Keep the <b>Lesson 6</b> page of bro.dmcsemail.org open in another tab.',
    'You have two jobs. The <b>Builder</b> places the blocks on their Chromebook. The <b>Reader</b> reads each step out loud and checks every block against the picture. Switch jobs at Part 2. You share one micro:bit, and each of you types your own answers in your own guide.',
    'Stuck? First try the <b>If it didn’t work</b> box. Then ask your partner, then the <b>Code Coach</b> Gem (link on the lesson page). Then raise your hand.'])

g.callout('📌 QUICK REVIEW — study this page for the quiz',
          big='Predict, run, compare, change one thing, retest.',
          lines=['What to know:'], bullets=[
    'A <b>bug</b> is a mistake in a program. To <b>debug</b> is to find the bug and fix it.',
    'An <b>off-by-one</b> bug makes a loop run one time too few or one time too many, like <b>from 0 to 3</b> when you needed <b>0 to 4</b>.',
    'A <b>bug log</b> is a table where you write each bug: what you expected, what happened and what you changed.'])

g.key_words([
    ('bug', 'A mistake in a program that makes it do the wrong thing.', 'The dot never moves'),
    ('debug', 'To find a bug and fix it.', 'Change 3 to 4, then test again'),
    ('off-by-one', 'A bug where a loop runs one time too few or too many.', 'for index from 0 to 3 lights 4 LEDs, not 5'),
    ('bug log', 'A table that records each bug and how you fixed it.', 'Bug 2: expected 1 LED, got 2'),
])

g.banner('Warm-up — The Flat Cookies')
g.question('You follow a cookie recipe, but the cookies come out flat. How would you figure out which step went wrong without starting over from the beginning?',
           'First I would… Then I would…')

g.banner('Read This First — How Programmers Find Bugs')
g.p('Every programmer writes bugs. A <b>bug</b> is a mistake that makes a program do the wrong thing. The program still runs. It just does something you didn’t want.')
g.p('To <b>debug</b> means to find the bug and fix it. Guessing and changing lots of blocks at once usually makes things worse. Programmers use a routine instead:')
g.table(['Step', 'What you do'], [
    ['<b>1. Predict</b>', 'Read the blocks. Say what you think the program will do.'],
    ['<b>2. Run</b>', 'Run it in the simulator.'],
    ['<b>3. Compare</b>', 'What did you want? What happened? Where is the difference?'],
    ['<b>4. Change one thing</b>', 'Change only one block or one number.'],
    ['<b>5. Retest</b>', 'Run it again. Fixed? Write it down. Not fixed? Go back to step 3.'],
], widths=[30, 70])
g.p('One common bug is <b>off-by-one</b>. The loop runs one time too few or one time too many. Remember that the LEDs are numbered 0 to 4. A loop <b>from 0 to 4</b> runs 5 times. A loop <b>from 0 to 3</b> runs only 4 times.')
g.p('You will write each bug in a <b>bug log</b>. It’s a table that keeps track of what you expected, what happened and what you changed.')
g.callout('WORKED EXAMPLE', [
    '<b>Goal:</b> show a heart when you press A. <b>The program:</b> on button <b>B</b> pressed, show icon (heart).',
    '<b>Predict:</b> I press A and see a heart. <b>Run:</b> I press A. Nothing happens. <b>Compare:</b> the heart only shows when I press B.',
    '<b>Change one thing:</b> click B and pick A. <b>Retest:</b> I press A and the heart shows. Fixed.'])
g.callout('THE BIG IDEA', big='Don’t guess. Predict, run, compare, change one thing, retest.')

g.banner('Part 1 — Bug 1: The Short Row')
g.p('<b>Goal:</b> light <b>all 5 LEDs</b> in the top row. Here is the program. It has a bug.')
g.img('g8-l6-bug1', 260)
g.steps([
    'Go to <b>makecode.microbit.org</b>. Check that you’re signed in with Clever (top right).',
    'Click <b>New Project</b>. Name it <b>L6 Bugs</b>.',
    'Drag the <b>forever</b> block onto the list of categories to delete it. You won’t need it.',
    'Click <b>Loops</b>. Drag <b>for index from 0 to 4</b> into <b>on start</b>.',
    'Click the <b>4</b>. Type <b>3</b>. Now it matches the picture, bug and all.',
    'Click <b>Led</b>. Drag <b>plot x [0] y [0]</b> inside the for block.',
    'Drag the round <b>index</b> from the top of the for block onto the 0 after x.',
    'Reader: check every block against the picture. Don’t fix anything yet.'])
g.number('Use the routine on Bug 1. Fill in each row.')
q2 = g.q
g.table(['Step', 'What I wrote down'], [
    ['<b>1. Predict:</b> how many LEDs will light?', ''],
    ['<b>2 and 3. Run and compare:</b> which LEDs lit? Which one is missing?', ''],
    ['<b>4. Change one thing:</b> what did you change?', ''],
    ['<b>5. Retest:</b> did all 5 light? Did you test on the real micro:bit too?', ''],
], widths=[50, 50])
g.steps(['Download your fixed program to the micro:bit. Check all 5 LEDs on the real one.'], start=9)
g.callout('✅ CHECK YOUR ANSWER', [
    f'When Question {q2} is done, open the Lesson 6 page and click <b>Check: Bug 1</b>. If you missed something, add one sentence saying what you see now.'])
g.callout('IF IT DIDN’T WORK', bullets=[
    'Nothing lights at all? Check that <b>plot</b> is inside the for block, and that the for block is inside <b>on start</b>.',
    'Only one LED lights? Check that the round <b>index</b> is after <b>x</b>, not a number.',
    'The real micro:bit didn’t change? Click <b>Download</b> again and wait for it to finish.'])

g.banner('Part 2 — Bugs 2 and 3: Keep a Bug Log')
g.p('Switch jobs now. The new Builder uses the same <b>L6 Bugs</b> project.')
g.p('<b>Bug 2. Goal:</b> light only <b>one</b> LED, the middle of the top row, (2, 0). Here is the program:')
g.img('g8-l6-bug2', 300)
g.steps([
    'Make sure your for block says <b>from 0 to 4</b> (your Part 1 fix).',
    'Click <b>Logic</b>. Drag <b>if true then</b> inside the for block, above plot.',
    'Drag the <b>plot</b> block into the if block.',
    'Click <b>Logic</b>. Drag the <b>0 &lt; 0</b> block onto the word <b>true</b>.',
    'Click the <b>&lt;</b> sign. Pick <b>&gt;</b>.',
    'Drag the round <b>index</b> from the for block onto the first 0. Click the second 0 and type <b>2</b>.',
    'Use the routine. Find the bug and fix it. Write it in the bug log below.'])
g.p('<b>Bug 3. Goal:</b> a dot slides to the right across the middle row. (It’s OK if it slides off the edge. You fixed that in Lesson 4.)')
g.img('g8-l6-bug3', 340)
g.steps([
    'Drag the for block out of <b>on start</b> onto the list of categories to delete it.',
    'Click <b>Variables</b>, then <b>Make a Variable</b>. Name it <b>x</b>.',
    'Drag <b>set x to 0</b> into on start. Then drag <b>change x by 1</b> under it.',
    'Click <b>Basic</b>. Drag <b>forever</b> onto an empty spot.',
    'Click <b>Basic</b>, then <b>… more</b>. Drag <b>clear screen</b> into forever.',
    'Click <b>Led</b>. Drag <b>plot x [0] y [0]</b> under clear screen. Drag <b>x</b> from Variables onto the 0 after x. Type <b>2</b> after y.',
    'Click <b>Basic</b>. Drag <b>pause (ms) 100</b> under plot. Type <b>200</b>.',
    'Run it. Then use <b>Debug mode</b>: click the <b>bug button 🐞</b> under the simulator, and click <b>Step</b> a few times. Watch <b>x</b> in the Variables list. Does it ever change?',
    'Click the bug button again to leave Debug mode. Fix the bug and retest.',
    'Download your fixed Bug 3 to the micro:bit.'], start=1)
g.number('Fill in the bug log. Row 1 is done for you.')
q3 = g.q
g.table(['Bug', 'What I expected', 'What happened', 'What I changed', 'Fixed after retest?'], [
    ['<i>1</i>', '<i>All 5 top LEDs</i>', '<i>Only 4 lit. (4, 0) stayed off.</i>', '<i>for index from 0 to 3 → 0 to 4</i>', '<i>Yes</i>'],
    ['2', '', '', '', ''],
    ['3', '', '', '', ''],
], widths=[8, 20, 26, 28, 18], fills={(0, i): EX for i in range(5)})
g.callout('✅ CHECK YOUR ANSWER', [
    f'When Question {q3} is done, open the Lesson 6 page and click <b>Check: Bugs 2 and 3</b>. If you missed something, add one sentence saying what you see now.'])
g.steps([
    f'{cap(SHARE)}. Paste it under Question {q3 + 1}.',
    f'{cap(SCREENSHOT)}. Click in the screenshot row under Question {q3 + 1} and {PASTE}.'], start=11)
g.number('My fixed Bug 3 program.')
g.table(None, [
    ['<b>Share link</b>', ''],
    ['<b>Screenshot of my blocks</b>', ''],
    ['<b>What the dot did on the real micro:bit</b>', ''],
], widths=[35, 65])
g.callout('IF IT DIDN’T WORK', bullets=[
    'Bug 2: still two LEDs? Look at the sign. Which sign is true only when index is exactly 2?',
    'Bug 3: the dot sits still? In Debug mode, x stays at 1. Which block changes x, and does it run only once?',
    'Can’t find <b>clear screen</b>? Click <b>Basic</b>, then <b>… more</b> under it.'])

g.callout('DID YOU KNOW?', [
    'In 1947, Grace Hopper’s team found a real moth stuck inside the Harvard Mark II computer. They taped it into their notebook and wrote “First actual case of bug being found.” Their notebook was a bug log.'])

g.banner('Wrap Up')
g.question('Which step of the routine helped you most today? Tell about one bug where it helped.',
           'The step that helped most was… On Bug …, it helped because…', lines=3)

g.callout('BEFORE YOU FINISH', checklist=[
    'Warm-up: Question 1 is answered.',
    f'Part 1: Question {q2} has all four rows, and you opened the check.',
    f'Part 2: Question {q3} has rows 2 and 3 of the bug log, and you opened the check. Question {q3 + 1} has your share link, screenshot and what the dot did.',
    f'Wrap Up: Question {q3 + 2} names a step and a bug.'])

g.callout('DONE EARLY?', [
    'Pick one. Write what you did below.',
    '<b>A.</b> Make the Bug 3 dot wrap around like Lesson 4: add <b>if x &gt; 4 then set x to 0</b> at the end of forever.',
    '<b>B.</b> Bug swap. Change one block in your fixed program to make a new bug. Your partner uses the routine to find it. Then switch.',
    '<b>C.</b> Open the <b>Code Coach</b> Gem. Type: <i>Describe a short micro:bit program with one bug in it. Use block names. Don’t tell me the bug until I guess.</i>'])
g.response('I picked… What happened…')

g.build('g8-u1-l6')
