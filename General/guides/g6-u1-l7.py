# Grade 6 · Unit 1 · Lesson 7: Fix It Yourself. Build: python3 -I g6-u1-l7.py
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from guide import Guide

GRAY = ('#F1F2F4', '#6B7280')

g = Guide('Fix It Yourself', 6, 1, 'Digital Launch', 7,
          'What should I try before I raise my hand?', 'blue')

g.callout('HOW THIS WORKS', [
    'You and your partner work through this guide in order. Keep the <b>Lesson 7</b> page of bro.dmcsemail.org open in another tab.',
    'Partner A reads each step out loud. Switch readers at the start of each Part. Each of you types your own answers in your own copy of this guide.',
    'Your teacher can see this guide while you work. It saves by itself, so there is nothing to turn in.',
    'Stuck? 1) Reread the step. 2) Ask your partner. 3) Check the Lesson 7 page. 4) Raise your hand.'])

g.callout('📌 QUICK REVIEW — study this page for the quiz',
          big='Describe the problem, then try the easiest fixes first.',
          lines=['What to know:'], bullets=[
    'To <b>troubleshoot</b> is to find and fix a problem step by step.',
    'A good problem description says what you did, what you expected, and what happened instead (the <b>symptom</b>).',
    'A troubleshooting <b>checklist</b> starts with the easiest and most likely fixes, like checking cables or doing a <b>restart</b>.'])

g.key_words([
    ('troubleshoot', 'Find and fix a problem, one step at a time.', 'Checking the Wi-Fi when a page won’t load'),
    ('symptom', 'What you see that tells you something is wrong.', '“The screen is black”'),
    ('checklist', 'A list of things to try, in order.', '1. Is it charged? 2. Is it on?'),
    ('restart', 'Turn a device all the way off, then back on.', 'Holding the power button, then pressing it again'),
])

g.banner('Warm-up — “It’s Broken!”')
g.question('Your friend says, “My Chromebook is broken!” What questions would you ask them before you try to help?',
           'I would ask … and …')

g.banner('Read This First — Describe, Then Check')
g.p('Before you can fix a problem, you have to describe it clearly. “It’s broken” doesn’t help anyone. A good description has three parts:')
g.table(['What I did', 'What I expected', 'What happened (the symptom)'], [
    ['I clicked my Lesson 6 guide link.', 'My guide would open.', 'The page said “You need access.”'],
], widths=[33, 33, 34])
g.p('Next, <b>troubleshoot</b> with a checklist. Try the <b>easiest</b> and <b>most likely</b> fixes first. Don’t start by doing something big, like resetting the whole Chromebook.')
g.table(['Order', 'Try this', 'Why it comes here'], [
    ['1', 'Check the obvious: Is it charged? Is Wi-Fi on? Am I signed in to my school account?', 'Fast, and often the answer'],
    ['2', 'Reload the page (Ctrl + R) or close and reopen the tab.', 'Fixes many page problems'],
    ['3', '<b>Restart</b> the Chromebook.', 'Clears out a lot of little glitches'],
    ['4', 'Ask your partner. Then raise your hand and describe the problem.', 'Now you have good information to share'],
], widths=[10, 60, 30])
g.callout('THE BIG IDEA', big='Easy and likely fixes first. Big fixes last.')

g.banner('Part 1 — Describe It Clearly')
g.number('Turn each vague complaint into a clear description. The first one is done for you.')
g.table(['Vague complaint', 'What I did', 'What I expected', 'What happened'], [
    ['“The internet is broken.”', 'I opened Drive.', 'My files would show.', 'The page said “No internet.”'],
    ['“My sound doesn’t work.”', '', '', ''],
    ['“My Doc is messed up.”', '', '', ''],
], widths=[25, 25, 25, 25], fills={(0, c): GRAY for c in range(4)})

g.banner('Part 2 — Use the Checklist')
g.p('Each story below is made up. Use the checklist from Read This First to decide what to try <b>first</b> and what to try <b>next</b>.')
g.number('Fill in the table.')
g.table(['Problem', 'Try first', 'Try next'], [
    ['The Chromebook screen stays black when you open the lid.', 'Plug it in. It may be out of charge.', 'Hold the power button to turn it on.'],
    ['A website just shows a spinning circle.', '', ''],
    ['You can’t type in your Survival Guide. It says “View only.”', '', ''],
    ['The keyboard types the wrong letters.', '', ''],
], widths=[40, 30, 30], fills={(0, c): GRAY for c in range(3)})
g.question('Why is it smart to try the easy fixes before the big ones?',
           'It is smart because …')

g.banner('Part 3 — Write a Fix-It Checklist')
g.p('Now write a checklist a new student could follow for one common Chromebook problem.')
g.steps([
    'Pick one problem: <b>the Wi-Fi won’t connect</b>, <b>a page won’t load</b>, or <b>there is no sound</b>.',
    'With your partner, list everything you could try. Then put the list in order: easiest and most likely first.',
    'Write your checklist in the table below. Use at least four steps.',
    'Trade with another pair. Read their checklist. Would it work? Tell them one step to add or move.',
])
g.number('My fix-it checklist.')
g.table(['Problem:', ''], [
    ['Step 1', ''],
    ['Step 2', ''],
    ['Step 3', ''],
    ['Step 4', ''],
    ['If none of these work', ''],
], widths=[25, 75])
g.question('What did the other pair tell you to change? Did you agree?',
           'They said … I agreed / didn’t agree because …')

g.p('<b>Add to your Survival Guide.</b> Open it and find <b>Section 6 — Fix It Yourself</b>. Copy your checklist there as a numbered list. Add a sentence that tells a new student how to describe a problem: what I did, what I expected, what happened.')
g.callout('CHECK YOURSELF', checklist=[
    'Section 6 has a numbered checklist with at least four steps, easiest first.',
    'Section 6 explains the three parts of a good problem description.'])

g.banner('Wrap Up')
g.question('What will you try now before you raise your hand? Name two steps.',
           'Before I raise my hand, I will … and …', lines=2)

g.callout('BEFORE YOU FINISH', checklist=[
    'Warm-up: Question 1 is answered.',
    'Part 1: Question 2 has clear descriptions for both complaints.',
    'Part 2: Question 3 is filled in. Question 4 is answered.',
    'Part 3: Question 5 has at least four steps. Question 6 is answered. Section 6 of your Survival Guide is done.',
    'Wrap Up: Question 7 names two steps.'])

g.callout('DONE EARLY?', [
    'Make your checklist into a decision tree: draw it on paper with Yes/No questions, like “Is the Wi-Fi icon on? Yes → … No → …”. Show your teacher.'])
g.response('My first Yes/No question is …')

g.build('g6-u1-l7')
