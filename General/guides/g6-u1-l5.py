# Grade 6 · Unit 1 · Lesson 5: Show, Don't Tell. Build: python3 -I g6-u1-l5.py
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from guide import Guide, PASTE

GRAY = ('#F1F2F4', '#6B7280')

g = Guide('Show, Don’t Tell', 6, 1, 'Digital Launch', 5,
          'How can a picture explain a step better than words?', 'blue')

g.callout('HOW THIS WORKS', [
    'You and your partner work through this guide in order. Keep the <b>Lesson 5</b> page of bro.dmcsemail.org open in another tab.',
    'Partner A reads each step out loud. Switch readers at the start of each Part. Each of you takes your own screenshots and types your own answers.',
    'Your teacher can see this guide while you work. It saves by itself, so there is nothing to turn in.',
    'Stuck? 1) Reread the step. 2) Ask your partner. 3) Check the Lesson 5 page. 4) Raise your hand.'])

g.callout('📌 QUICK REVIEW — study this page for the quiz',
          big='A labeled screenshot shows exactly where to click.',
          lines=['What to know:'], bullets=[
    'A <b>screenshot</b> is a picture of what is on your screen. On a Chromebook: <b>Ctrl + Shift + Show windows</b>.',
    'To <b>crop</b> means to cut off the parts of a picture you don’t need.',
    'A <b>label</b> points to one spot in the picture. A <b>caption</b> is a sentence under the picture that explains it.'])

g.key_words([
    ('screenshot', 'A picture of what is on your screen.', 'A picture of the Drive “+ New” button'),
    ('crop', 'Cut off the parts of a picture you don’t need.', 'Cutting a full-screen picture down to one button'),
    ('label', 'A word or arrow that points to one spot in a picture.', 'A red arrow that says “Click here”'),
    ('caption', 'A sentence under a picture that explains it.', '“Step 2: Click + New, then New folder.”'),
])

g.banner('Warm-up — Words or Picture?')
g.question('Think of a time someone gave you directions (to a place, a game level, a recipe). Would a picture have helped? Why?',
           'A picture would / wouldn’t have helped because …')

g.banner('Read This First — The Screenshot Tool')
g.p('A <b>screenshot</b> is a picture of your screen. It shows a reader exactly what to look for, so they don’t have to guess.')
g.p('On a Chromebook, press <b>Ctrl + Shift + Show windows</b>. (Show windows is the key above the 6 that looks like a box with two lines.) A toolbar appears at the bottom of the screen.')
g.table(['Button in the toolbar', 'What it captures'], [
    ['<b>Partial</b> (the dotted box)', 'Only the part you drag a box around. Use this one most of the time.'],
    ['<b>Window</b>', 'One whole window.'],
    ['<b>Full screen</b>', 'Everything on the screen.'],
], widths=[35, 65])
g.p('The picture is copied, so you can paste it with <b>Ctrl + V</b>. It is also saved in your <b>Downloads</b> folder.')
g.callout('THE BIG IDEA', big='A small, labeled picture beats a long paragraph of directions.')

g.banner('Part 1 — Take a Partial Screenshot')
g.steps([
    'Open a new tab and go to <b>drive.google.com</b>.',
    'Press <b>Ctrl + Shift + Show windows</b>. Make sure <b>Partial</b> is chosen in the toolbar.',
    'Drag a box around only the <b>+ New</b> button. Click <b>Capture</b>.',
    f'Come back to this guide. Click in the box under Question 2 and {PASTE}.',
])
g.number('Paste your partial screenshot of the + New button.')
g.response('(paste your screenshot here)', lines=1)
g.question('Why is a small screenshot of just the button better than a screenshot of the whole screen?',
           'A small screenshot is better because …')

g.banner('Part 2 — Size, Crop and Caption')
g.p('Sometimes your screenshot shows too much. You can fix it right in Google Docs.')
g.callout('WORKED EXAMPLE', [
    'Here is a good caption: <b>“Step 1: Click + New in the top left corner of Drive.”</b> It says the step number, what to click and where it is.',
    'A weak caption says only “Drive.” It doesn’t tell the reader what to do.'])
g.steps([
    'Take a <b>Full screen</b> screenshot of Drive this time. Paste it in the box under Question 4.',
    'Click the picture once. Blue squares appear at its corners. Drag a corner square inward to make the picture smaller.',
    'With the picture still selected, click the <b>Crop</b> button on the toolbar (it looks like two overlapping corners). Drag the black bars inward until only the left side of Drive shows. Press <b>Enter</b>.',
    'Click just below the picture. Type a caption that tells a reader what to click and where.',
], start=5)
g.number('My cropped and captioned screenshot.')
g.response('(paste, crop and caption here)', lines=2)
g.callout('CHECK YOURSELF', checklist=[
    'The picture is cropped so only the part that matters shows.',
    'Your caption says what to click and where it is.'])

g.banner('Part 3 — Add Pictures to Your Survival Guide')
g.p('A new student learns faster with pictures. Add labeled screenshots to your Survival Guide.')
g.steps([
    'Open your Survival Guide and find <b>Section 4 — Show, Don’t Tell</b>.',
    'Pick one task from Section 2 (making a folder or searching Drive). Take a partial screenshot for each of its first two steps.',
    'Paste each screenshot into Section 4. Crop and size it so it is not bigger than half the page.',
    'Under each picture, add a caption that starts with the step number, like <b>“Step 1: …”</b>.',
    'Above each picture, add a short <b>label</b> in bold that says what to look for, such as <b>Click the + New button</b>. (Press <b>Ctrl + B</b> to make it bold.)',
], start=9)
g.question('Ask your partner to read Section 4 without looking at your screen first. Could they tell where to click? What did they say?',
           'My partner said … I changed …')
g.callout('CHECK YOURSELF', checklist=[
    'Section 4 has at least two screenshots.',
    'Every screenshot is cropped and has a caption with a step number.'])

g.banner('Wrap Up')
g.question('When is a screenshot better than words? When are words enough? Give one example of each.',
           'A screenshot is better when … Words are enough when …', lines=3)

g.callout('BEFORE YOU FINISH', checklist=[
    'Warm-up: Question 1 is answered.',
    'Part 1: Question 2 has a partial screenshot. Question 3 is answered.',
    'Part 2: Question 4 has a cropped screenshot with a caption.',
    'Part 3: Section 4 of your Survival Guide has two captioned screenshots. Question 5 is answered.',
    'Wrap Up: Question 6 gives one example of each.'])

g.callout('DONE EARLY?', [
    'Press <b>Ctrl + Shift + Show windows</b> and find the <b>video camera</b> button in the toolbar. It records your screen. What could a screen recording show a new student that a screenshot can’t?'])
g.response('A screen recording could show …')

g.build('g6-u1-l5')
