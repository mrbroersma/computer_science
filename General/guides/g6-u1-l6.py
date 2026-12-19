# Grade 6 · Unit 1 · Lesson 6: Whose Is It? Build: python3 -I g6-u1-l6.py
# Image search: Google Images with the Creative Commons filter and SafeSearch on (no Wikimedia Commons).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from guide import Guide

GRAY = ('#F1F2F4', '#6B7280')

g = Guide('Whose Is It?', 6, 1, 'Digital Launch', 6,
          'Can I use any picture I find online?', 'blue')

g.callout('HOW THIS WORKS', [
    'You and your partner work through this guide in order. Keep the <b>Lesson 6</b> page of bro.dmcsemail.org open in another tab.',
    'Partner A reads each step out loud. Switch readers at the start of each Part. Each of you types your own answers in your own copy of this guide.',
    'Your teacher can see this guide while you work. It saves by itself, so there is nothing to turn in.',
    'Stuck? 1) Reread the step. 2) Ask your partner. 3) Check the Lesson 6 page. 4) Raise your hand.'])

g.callout('📌 QUICK REVIEW — study this page for the quiz',
          big='Just because you can find it doesn’t mean you can use it.',
          lines=['What to know:'], bullets=[
    '<b>Copyright</b> means the creator owns their work. Others need permission to use it.',
    '<b>Creative Commons</b> pictures come with permission, as long as you follow the rules, like giving credit. <b>Public domain</b> pictures are free for anyone.',
    '<b>Attribution</b> means giving credit: who made it, where you found it, and its license.',
    'Using someone’s work and acting like it’s yours is <b>plagiarism</b>.'])

g.key_words([
    ('copyright', 'A law that says the creator owns their work.', 'A photographer owns the photos they take'),
    ('Creative Commons', 'Licenses that let others use work if they follow the rules.', 'CC BY: use it, but give credit'),
    ('public domain', 'Work that no one owns anymore, so anyone can use it.', 'Very old paintings'),
    ('attribution', 'Credit that says who made something and where it came from.', '“Photo by Ana Ruiz, Flickr, CC BY”'),
    ('plagiarism', 'Using someone’s work and acting like it’s yours.', 'Pasting a picture with no credit'),
])

g.banner('Warm-up — Your Work')
g.question('Imagine you drew a great picture and someone posted it online as their own. How would you feel? What would you want them to do?',
           'I would feel … I would want them to …')

g.banner('Read This First — Who Owns a Picture?')
g.p('When someone makes a picture, a song or a story, they own it. This is called <b>copyright</b>. It starts the moment they make it, even if there is no © symbol.')
g.p('Most pictures online are copyrighted. You can’t just paste them into your work. But some creators give permission ahead of time:')
g.table(['Kind of picture', 'Can I use it?', 'What I must do'], [
    ['Copyrighted (most pictures)', 'Not without permission', 'Ask the creator, or find a different picture.'],
    ['<b>Creative Commons</b>', 'Yes, if I follow its rules', 'Give credit. Some licenses have more rules.'],
    ['<b>Public domain</b>', 'Yes', 'Giving credit is still the kind thing to do.'],
], widths=[33, 27, 40])
g.p('<b>Attribution</b> (giving credit) answers three questions: Who made it? Where did I find it? What is its license?')
g.callout('THE BIG IDEA', big='Use pictures you have permission for, and always give credit.')

g.banner('Part 1 — Allowed or Not?')
q2 = g.number('Decide whether each use is OK. Write <b>Yes</b> or <b>No</b> and a reason. The first one is done for you.')
g.table(['Situation', 'OK?', 'Why'], [
    ['Mia uses a public domain painting in her slides and credits it.', 'Yes', 'Public domain is free to use, and she gave credit.'],
    ['Jon copies a photo from a news website into his report with no credit.', '', ''],
    ['Kai uses a Creative Commons (CC BY) picture and writes who made it and where he found it.', '', ''],
    ['Ella takes a picture of her own dog and uses it.', '', ''],
    ['Max pastes a cartoon character from a search, then writes “Google” as the credit.', '', ''],
], widths=[50, 12, 38], fills={(0, c): GRAY for c in range(3)})
g.question('Why isn’t “Google” a good credit for a picture? (Hint: Did Google make it?)',
           '“Google” isn’t a good credit because …')

g.banner('Part 2 — Find a Picture You Can Use')
g.p('Google Images can show only pictures with Creative Commons licenses. You turn this on with a filter.')
g.steps([
    'Open a new tab and go to <b>images.google.com</b>.',
    'Search for a picture for your Survival Guide, such as <b>chromebook</b> or <b>school backpack</b>.',
    'Under the search bar, click <b>Tools</b>. Then click <b>Usage rights</b> and choose <b>Creative Commons licenses</b>.',
    'Pick a picture and click it. On the right, click the website name or <b>Visit</b> to go to the page where the picture lives.',
    'On that page, find the creator’s name and the license (it often starts with “CC”). Write them in the table below.',
])
g.callout('HEADS UP', ['Stay on school-appropriate pictures. If a page asks you to sign in or download something, close it and pick a different picture.'])
g.number('Fill in the credit for your picture.')
g.table(['', 'My picture'], [
    ['<b>What it shows</b>', ''],
    ['<b>Creator (who made it)</b>', ''],
    ['<b>Source (website name and link)</b>', ''],
    ['<b>License (for example, CC BY)</b>', ''],
], widths=[40, 60])
g.callout('WORKED EXAMPLE', ['Put the credit together in one line under the picture: <b>“Chromebook on a desk” by Ana Ruiz, Flickr, CC BY 2.0</b>.'])
g.question('Write the one-line credit for your picture.',
           '“…” by …, …, …')

g.banner('Part 3 — Credit It in Your Survival Guide')
g.steps([
    'Go back to your Google Images tab. Right-click your picture and choose <b>Copy image</b>.',
    'Open your Survival Guide. Find <b>Section 5 — Using Pictures Fairly</b>. Paste the picture.',
    'Size the picture so it is not too big. Under it, type your one-line credit from Question 5.',
    'Under the credit, write 2 or 3 sentences that tell a new student how to find pictures they are allowed to use.',
], start=6)
g.callout('CHECK YOURSELF', checklist=[
    'Section 5 has a Creative Commons picture with a full credit: creator, source and license.',
    'Section 5 tells a new student how to use the Usage rights filter.'])

g.banner('Wrap Up')
g.question('A friend says, “If it’s on the internet, it’s free to use.” Is that true? Explain using two words from today.',
           'That is not true because … ', lines=3)

g.callout('BEFORE YOU FINISH', checklist=[
    'Warm-up: Question 1 is answered.',
    'Part 1: Question 2 has Yes or No and a reason for each. Question 3 is answered.',
    'Part 2: Question 4 has all four parts. Question 5 is a one-line credit.',
    'Part 3: Section 5 of your Survival Guide has a credited picture and tips.',
    'Wrap Up: Question 6 uses two Key Words.'])

g.callout('DONE EARLY?', [
    'Go to <b>creativecommons.org/about/cclicenses</b>. Find what <b>NC</b> and <b>ND</b> mean in a license. Write what each one lets you do or not do.'])
g.response('NC means … ND means …')

g.build('g6-u1-l6')
