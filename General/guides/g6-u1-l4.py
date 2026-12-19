# Grade 6 · Unit 1 · Lesson 4: Make It Readable. Build: python3 -I g6-u1-l4.py
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from guide import Guide, PASTE

SHOT = ('take a screenshot: press <b>Ctrl + Shift + Show windows</b> (the key above the 6) and drag a box around your guide. Choose <b>Capture</b>')
GRAY = ('#F1F2F4', '#6B7280')

g = Guide('Make It Readable', 6, 1, 'Digital Launch', 4,
          'What makes a document easy to read?', 'blue')

g.callout('HOW THIS WORKS', [
    'You and your partner work through this guide in order. Keep the <b>Lesson 4</b> page of bro.dmcsemail.org open in another tab.',
    'Partner A reads each step out loud. Switch readers at the start of each Part. Each of you types your own answers and formats your own Survival Guide.',
    'Quiz 1 (Lessons 1 to 4) comes after this lesson. The Quick Review boxes in your guides are what to study.',
    'Stuck? 1) Reread the step. 2) Ask your partner. 3) Check the Lesson 4 page. 4) Raise your hand.'])

g.callout('📌 QUICK REVIEW — study this page for the quiz',
          big='Formatting helps a reader find what they need fast.',
          lines=['What to know:'], bullets=[
    '<b>Headings</b> split a document into sections a reader can jump to.',
    'Lists and <b>tables</b> make steps and facts easy to scan.',
    '<b>Keyboard shortcuts</b> are key combos that do a job fast: Ctrl + C copies, Ctrl + V pastes, Ctrl + Z undoes.'])

g.key_words([
    ('format', 'How text looks and is arranged: size, bold, lists, headings.', 'Making a title big and bold'),
    ('heading', 'A short title at the start of a section.', '“Section 2 — Organizing Your Drive”'),
    ('table', 'Rows and columns that hold information in boxes.', 'The Key Words table on this page'),
    ('keyboard shortcut', 'Keys pressed together to do a job fast.', 'Ctrl + Z to undo'),
])

g.banner('Warm-up — Wall of Text')
g.p('Read this fast: <i>to log in open the Chromebook and click your name then type your passphrase then if it doesn’t work check caps lock and try again and if it still doesn’t work ask the teacher and don’t ask a friend for their password ever.</i>')
g.question('Was that easy to read? What would make it easier?',
           'It was … It would be easier if …')

g.banner('Read This First — Format for the Reader')
g.p('To <b>format</b> a document means to choose how the text looks and how it is arranged. Good formatting isn’t about looking fancy. It helps the reader find things fast.')
g.table(['Tool', 'Use it for', 'Example'], [
    ['<b>Title</b>', 'The name of the whole document, once at the top.', 'New Student Survival Guide'],
    ['<b>Heading</b>', 'The name of each section.', 'Section 1 — Logging In and Staying Safe'],
    ['<b>Numbered list</b>', 'Steps that happen in order.', '1. Open the lid. 2. Click your name.'],
    ['<b>Bullet list</b>', 'Tips that can go in any order.', '• Never share your password'],
    ['<b>Table</b>', 'Facts that line up in rows and columns.', 'This table!'],
], widths=[20, 45, 35])
g.callout('THE BIG IDEA', big='Good formatting is for the reader, not for decoration.')

g.banner('Part 1 — Keyboard Shortcuts')
g.p('A <b>keyboard shortcut</b> is a set of keys you press together. Hold the first key down, then tap the second one.')
g.table(['Shortcut', 'What it does'], [
    ['<b>Ctrl + C</b>', 'Copy the selected text'],
    ['<b>Ctrl + V</b>', 'Paste it'],
    ['<b>Ctrl + Z</b>', 'Undo your last change'],
    ['<b>Ctrl + Tab</b>', 'Switch to the next tab in Chrome'],
], widths=[30, 70])
g.steps([
    'Select the Big Idea sentence above by dragging across it. Press <b>Ctrl + C</b>.',
    'Click in the box under Question 2. Press <b>Ctrl + V</b>. The sentence appears.',
    'Press <b>Ctrl + Z</b>. The sentence disappears. Press <b>Ctrl + V</b> again to bring it back.',
    'Press <b>Ctrl + Tab</b> a few times. Watch it switch between your tabs. Come back to this guide.',
])
g.number('Paste the Big Idea here using Ctrl + V.')
g.response('(paste here)', lines=1)
g.question('Which shortcut do you think you will use the most? Why?',
           'I will use … the most because …')

g.banner('Part 2 — Format Your Survival Guide')
g.p('Your Survival Guide is plain text right now. Today you make it easy to read. In Google Docs, the <b>Normal text</b> menu on the toolbar sets titles and headings.')
g.steps([
    'Open your Survival Guide. (Use Drive search if you need to.)',
    'Click anywhere in the top line, <b>New Student Survival Guide</b>. Open the <b>Normal text</b> menu on the toolbar. Choose <b>Title</b>.',
    'Click in the line <b>Section 1 — Logging In and Staying Safe</b>. In the same menu, choose <b>Heading 1</b>.',
    'Do the same for every other Section line.',
    'Click the <b>Show tabs and outline</b> button at the top left of the page. Your headings now show as a list you can click to jump around.',
    'Select your tips in Section 1. Click the <b>Bulleted list</b> button on the toolbar.',
    'Select your steps in Section 2. Click the <b>Numbered list</b> button.',
    'Go to <b>Section 3 — Make It Readable</b>. Click <b>Insert</b>, then <b>Table</b>, and choose 2 columns by 4 rows.',
    'In the table, write four keyboard shortcuts a new student should know, and what each one does.',
    f'Scroll so your Section 3 table and a heading show on screen. Then {SHOT}. Click in the box under Question 4 and {PASTE}.',
], start=5)
g.number('Screenshot of my formatted Survival Guide.')
g.response('(paste your screenshot here)', lines=1)
g.callout('CHECK YOURSELF', checklist=[
    'Your guide has one Title and a Heading 1 for every section.',
    'Section 1 uses bullets, Section 2 uses numbers, and Section 3 has a table.'])

g.banner('Wrap Up')
g.question('Look at the Warm-up again. How would you format those directions for a new student? Name at least two tools from today and why you would use them.',
           'I would use … because … I would also use … because …', lines=3)

g.callout('BEFORE YOU FINISH', checklist=[
    'Warm-up: Question 1 is answered.',
    'Part 1: Question 2 has the pasted Big Idea. Question 3 is answered.',
    'Part 2: Question 4 has a screenshot. Your Survival Guide has a Title, headings, two kinds of lists and a table.',
    'Wrap Up: Question 5 names two formatting tools and why.'])

g.callout('DONE EARLY?', [
    'Find the shortcut for <b>bold</b> and for <b>select all</b>. (Hint: in Docs, press <b>Ctrl + /</b> to see every shortcut.) Add both to your Section 3 table, then write them below.'])
g.response('Bold is … Select all is …')

g.build('g6-u1-l4')
