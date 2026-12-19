# Grade 6 · Unit 1 · Lesson 3: A Place for Everything. Build: python3 -I g6-u1-l3.py
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from guide import Guide, PASTE

SHOT = ('take a screenshot: press <b>Ctrl + Shift + Show windows</b> (the key above the 6) and drag a box around your folder. Choose <b>Capture</b>')
GRAY = ('#F1F2F4', '#6B7280')

g = Guide('A Place for Everything', 6, 1, 'Digital Launch', 3,
          'Where did my file go?', 'blue')

g.callout('HOW THIS WORKS', [
    'You and your partner work through this guide in order. Keep the <b>Lesson 3</b> page of bro.dmcsemail.org open in another tab.',
    'Partner A reads each step out loud. Switch readers at the start of each Part. Each of you types your own answers and builds your own folders.',
    'Your teacher can see this guide while you work. It saves by itself, so there is nothing to turn in.',
    'Stuck? 1) Reread the step. 2) Ask your partner. 3) Check the Lesson 3 page. 4) Raise your hand.'])

g.callout('📌 QUICK REVIEW — study this page for the quiz',
          big='A good name and a good folder mean you never lose a file.',
          lines=['What to know:'], bullets=[
    'A good <b>file name</b> tells the class, the unit and what the file is for.',
    'A <b>folder</b> holds files that belong together, like a drawer.',
    'If a file is lost, use Drive <b>search</b>: type a word from its name.'])

g.key_words([
    ('file', 'One saved piece of work, like a Doc or a picture.', 'Your Lesson 1 guide'),
    ('folder', 'A place that holds files that belong together.', 'A “Unit 1” folder'),
    ('file name', 'The words you give a file so you can tell what it is.', 'CS U1 Typing Goals'),
    ('search', 'Finding a file by typing words from its name or inside it.', 'Typing “typing” in the Drive search bar'),
])

g.banner('Warm-up — Lost and Found')
g.question('Think of a time you lost something, like a paper, a toy or a file. How did you finally find it, or why couldn’t you?',
           'I lost … I found it by … / I couldn’t find it because …')

g.banner('Read This First — Names and Folders')
g.p('Google Drive can hold thousands of <b>files</b>. If they are all named “Untitled document,” you will never find the one you need.')
g.p('A good <b>file name</b> answers three questions: Which class? Which unit? What is it?')
g.table(['Bad name', 'Good name', 'Why it’s better'], [
    ['Untitled document', 'CS U1 Typing Goals', 'Tells the class, the unit and what is inside.'],
    ['stuff', 'CS U1 Survival Guide Notes', 'You can tell what it is without opening it.'],
], widths=[28, 32, 40])
g.p('A <b>folder</b> holds files that go together, like a drawer in a desk. Folders can go inside other folders.')
g.callout('THE BIG IDEA', big='If you name it well and put it in the right folder, you can always find it.')

g.banner('Part 1 — Name It Well')
q2 = g.number('Give each file a better name. Use the pattern <b>class, unit, what it is</b>. The first one is done for you.')
g.table(['What the file is', 'Bad name', 'Your better name'], [
    ['Notes from science class, Unit 2, about cells', 'notes', 'Science U2 Cell Notes'],
    ['A CS Unit 1 practice Doc about passwords', 'Untitled document', ''],
    ['A picture of your Unit 1 typing score', 'Screenshot 2026-09-02 10.14.33', ''],
    ['Your Unit 2 flowchart for CS', 'my flowchart final FINAL', ''],
], widths=[40, 25, 35], fills={(0, c): GRAY for c in range(3)})

g.banner('Part 2 — Build Your Folders')
g.p('Now you make a home for all your CS work. You will make a <b>6th Grade CS</b> folder with a <b>Unit 1</b> folder inside it.')
g.steps([
    'Open a new tab and go to <b>drive.google.com</b>.',
    'Click <b>+ New</b> (top left), then <b>New folder</b>. Name it <b>6th Grade CS</b>. Click <b>Create</b>.',
    'Double-click your new 6th Grade CS folder to open it.',
    'Click <b>+ New</b>, then <b>New folder</b> again. Name this one <b>Unit 1</b>. Click <b>Create</b>.',
    'Your activity guides were shared with you by the class website. Click <b>Shared with me</b> on the left.',
    'Find your <b>Lesson 1</b> guide. Right-click it. Choose <b>Organize</b>, then <b>Add shortcut</b>.',
    'Click <b>All locations</b> if you need to, then open <b>My Drive</b>, then <b>6th Grade CS</b>, then click <b>Unit 1</b>. Click <b>Add</b>.',
    'Do the same for your Lesson 2 and Lesson 3 guides.',
    f'Open your Unit 1 folder. Then {SHOT}. Click in the box under Question 3 and {PASTE}.',
])
g.number('Screenshot of my Unit 1 folder with three guides in it.')
g.response('(paste your screenshot here)', lines=1)
g.callout('CHECK YOURSELF', checklist=[
    'My Drive has a 6th Grade CS folder, with a Unit 1 folder inside.',
    'Your Lesson 1, 2 and 3 guides show up in the Unit 1 folder.'])

g.banner('Part 3 — Find a Lost File')
g.p('Sometimes a file still gets lost. Drive <b>search</b> finds it if you remember any word in its name.')
g.steps([
    'Click in the <b>Search in Drive</b> bar at the top of Drive.',
    'Type <b>Lock It Down</b> and press <b>Enter</b>. Your Lesson 2 guide should show up.',
    'Now search for your <b>Survival Guide</b> the same way. Open it.',
], start=10)
g.question('What did you type to find your Survival Guide? Why does a good file name make search work better?',
           'I typed … A good file name helps search because …')

g.p('<b>Add to your Survival Guide.</b> Find <b>Section 2 — Organizing Your Drive</b>. Write directions a new student could follow to make a 6th Grade CS folder and find a lost file. Use numbered steps.')
g.callout('CHECK YOURSELF', checklist=[
    'Section 2 has numbered steps for making a folder.',
    'Section 2 explains how to search for a lost file.'])

g.banner('Wrap Up')
g.question('Your friend says, “I just leave everything in My Drive and name it whatever.” What would you tell them, and why?',
           'I would tell them … because …', lines=3)

g.callout('BEFORE YOU FINISH', checklist=[
    'Warm-up: Question 1 is answered.',
    'Part 1: Question 2 has three better file names.',
    'Part 2: Question 3 has a screenshot of your Unit 1 folder.',
    'Part 3: Question 4 is answered. Section 2 of your Survival Guide has numbered steps.',
    'Wrap Up: Question 5 gives your friend a reason.'])

g.callout('DONE EARLY?', [
    'Make a <b>Unit 2</b> folder inside 6th Grade CS, ready for next unit. Then try this: in Drive search, click the <b>Type</b> button and choose <b>Documents</b>. What happens to the list?'])
g.response('When I chose Documents, …')

g.build('g6-u1-l3')
