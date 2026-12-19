# Grade 6 · Unit 1 · Lesson 8: Survival Guide Showcase. Build: python3 -I g6-u1-l8.py
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from guide import Guide

g = Guide('Survival Guide Showcase', 6, 1, 'Digital Launch', 8,
          'What does a new student need to know first?', 'blue')

g.callout('HOW THIS WORKS', [
    'Today you finish your Survival Guide, review a classmate’s guide and retake your typing check. Keep the <b>Lesson 8</b> page of bro.dmcsemail.org open in another tab.',
    'You work on your own guide, then trade with a partner for Part 2.',
    'Your teacher can see this guide while you work. It saves by itself, so there is nothing to turn in.',
    'Stuck? 1) Reread the step. 2) Ask your partner. 3) Check the Lesson 8 page. 4) Raise your hand.'])

g.callout('📌 QUICK REVIEW — study this page for the quiz',
          big='Work smart, safe and fair.',
          lines=['What to know:'], bullets=[
    '<b>Safe:</b> use a long passphrase, protect your device (physical security) and your information (cybersecurity), and follow acceptable use rules.',
    '<b>Smart:</b> name files well, use folders and search, and format documents with headings, lists and tables.',
    '<b>Fair:</b> use pictures you have permission for and give attribution.',
    '<b>Fix it:</b> describe the symptom, then troubleshoot with a checklist, easiest fixes first.'])

g.banner('Warm-up — The Most Important Tip')
g.question('If a new student could read only one section of your Survival Guide, which should it be? Why?',
           'They should read Section … because …')

g.banner('Part 1 — Finish Your Guide')
g.p('Use this checklist to finish your Survival Guide. Check off each box when your guide has it.')
g.callout('CHECK YOURSELF', checklist=[
    'A Title and a Heading 1 for every section (Lesson 4).',
    'Section 1: at least 3 safety tips, with one physical and one cyber tip (Lesson 2).',
    'Section 2: numbered steps to make a folder and find a lost file (Lesson 3).',
    'Section 3: a table of four keyboard shortcuts (Lesson 4).',
    'Section 4: at least two cropped screenshots with captions (Lesson 5).',
    'Section 5: a Creative Commons picture with a full credit (Lesson 6).',
    'Section 6: a fix-it checklist with at least four steps (Lesson 7).'])
g.question('Which item on the checklist was missing or needed the most work? What did you do to fix it?',
           'I needed to fix … I …')

g.banner('Part 2 — Peer Review')
g.steps([
    'Share your Survival Guide with your partner: click <b>Share</b> (top right), type their name, choose <b>Commenter</b>, and click <b>Send</b>.',
    'Open your partner’s guide from the email or from <b>Shared with me</b> in Drive.',
    'Read it as if you were a new student. Use the checklist above.',
    'Leave at least <b>two comments</b>: select some text, click <b>Insert</b>, then <b>Comment</b>. Make each comment specific, like “Step 3 doesn’t say where the button is. Add a screenshot?”',
    'Read the comments on your own guide. Fix what you agree with. Click <b>Resolve</b> on each comment you fixed.',
])
g.callout('WORKED EXAMPLE', [
    'Vague: <i>“Good job!”</i> or <i>“Fix this.”</i>',
    'Specific: <i>“Your passphrase tip is clear. Your Section 2 steps skip how to open the new folder.”</i>'])
g.question('Why did you share your guide as <b>Commenter</b> instead of Editor?',
           'I chose Commenter because …')
g.question('Write one specific comment you got. What did you change because of it?',
           'The comment said … I changed …')

g.banner('Part 3 — Typing Check, Again')
g.steps([
    'Open a new tab and go to <b>monkeytype.com</b>. Click <b>time</b>, then <b>60</b>.',
    'Take the test once. Write your numbers in the table.',
    'Find your baseline numbers in your <b>Lesson 1</b> guide, Question 5. Copy them into the table.',
], start=6)
g.number('My typing then and now.')
g.table(['', 'Lesson 1 (baseline)', 'Today'], [
    ['<b>Words per minute</b>', '', ''],
    ['<b>Accuracy</b>', '', ''],
], widths=[34, 33, 33])
g.question('Did you get faster, more accurate, or both? What will help you reach your goal for the year?',
           'I got … To reach my goal, I will …')

g.banner('Wrap Up')
g.question('Answer the unit question: How do I work smart, safe and fair on a computer? Use at least three Key Words from this unit.',
           'To work smart, I … To stay safe, I … To be fair, I …', lines=4)

g.callout('BEFORE YOU FINISH', checklist=[
    'Warm-up: Question 1 is answered.',
    'Part 1: Every box on the Survival Guide checklist is checked. Question 2 is answered.',
    'Part 2: You left two specific comments. Questions 3 and 4 are answered.',
    'Part 3: Question 5 has both rows filled in. Question 6 is answered.',
    'Wrap Up: Question 7 uses at least three Key Words.'])

g.callout('DONE EARLY?', [
    'Make your Survival Guide even better: add a <b>Table of contents</b> at the top. Click under the title, then <b>Insert</b>, then <b>Table of contents</b>. What does it do when you click a line in it?'])
g.response('When I click a line in the table of contents, …')

g.build('g6-u1-l8')
