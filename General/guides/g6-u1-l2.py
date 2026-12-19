# Grade 6 · Unit 1 · Lesson 2: Lock It Down. Build: python3 -I g6-u1-l2.py
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from guide import Guide

GRAY = ('#F1F2F4', '#6B7280')

g = Guide('Lock It Down', 6, 1, 'Digital Launch', 2,
          'How do I keep my account and my Chromebook safe?', 'blue')

g.callout('HOW THIS WORKS', [
    'You and your partner work through this guide in order. Keep the <b>Lesson 2</b> page of bro.dmcsemail.org open in another tab.',
    'Partner A reads each step out loud. Switch readers at the start of each Part. Each of you types your own answers in your own copy of this guide.',
    'Never type your real password into this guide or any website your teacher didn’t give you. All the passwords here are made up.',
    'Stuck? 1) Reread the step. 2) Ask your partner. 3) Check the Lesson 2 page. 4) Raise your hand.'])

g.callout('📌 QUICK REVIEW — study this page for the quiz',
          big='Keep the device safe and the account safe. Both matter.',
          lines=['What to know:'], bullets=[
    'A long <b>passphrase</b> of four or more random words is stronger and easier to remember than a short, tricky <b>password</b>.',
    '<b>Physical security</b> protects the device itself. <b>Cybersecurity</b> protects the information on it.',
    'The school’s <b>acceptable use</b> rules keep everyone safe. Breaking them has consequences.'])

g.key_words([
    ('password', 'A secret word or code that proves an account is yours.', 'Tr8!kz (short and hard to remember)'),
    ('passphrase', 'A password made of several random words.', 'purple tacos dance quietly'),
    ('physical security', 'Protecting the device itself from being lost, broken or taken.', 'Keeping your Chromebook in its case'),
    ('cybersecurity', 'Protecting the information on a device or account.', 'Locking your screen when you walk away'),
    ('acceptable use', 'The rules for how you may use the school’s technology.', 'Only use your own account'),
])

g.banner('Warm-up — What’s Worth Protecting?')
g.question('If someone else got into your school account, what could they see or do?',
           'They could see … They could …')

g.banner('Read This First — Strong Passwords')
g.p('A <b>password</b> proves that an account is yours. A computer can try millions of guesses a second, so a short password can be guessed fast.')
g.p('Long beats tricky. A <b>passphrase</b> is four or more random words strung together. It is long, so it is hard to guess. It is made of words, so it is easy to remember.')
g.table(['Made-up example', 'How strong?', 'Why'], [
    ['fluffy', 'Very weak', 'One common word. A computer guesses it right away.'],
    ['Fluffy2015!', 'Weak', 'A pet’s name and a year. People who know you could guess it.'],
    ['purple tacos dance quietly', 'Strong', 'Four random words. Very long, and nothing about you.'],
], widths=[32, 18, 50])
g.p('Two more rules: don’t share your password with friends, and don’t use the same password everywhere.')
g.callout('THE BIG IDEA', big='A long passphrase that only you know is the best lock for an account.')

g.banner('Part 1 — Password Practice')
g.steps([
    'Open a new tab and go to <b>beinternetawesome.withgoogle.com/interland</b>.',
    'Click the land called <b>Tower of Treasure</b>. This game is about strong passwords.',
    'Play until you finish the land, or until your teacher says to stop.',
])
g.question('What did Tower of Treasure teach you about making a strong password? Name one tip from the game.',
           'One tip from the game was …')
g.callout('WORKED EXAMPLE', ['To make a passphrase, pick four words that don’t belong together. Example: <i>purple</i> + <i>tacos</i> + <i>dance</i> + <i>quietly</i>. Never use your real one in schoolwork.'])
g.question('Make up a <b>practice</b> passphrase (not one you will really use). Then explain why it is stronger than “Soccer123”.',
           'My practice passphrase is … It is stronger because …')

g.banner('Part 2 — Two Kinds of Security')
g.p('<b>Physical security</b> protects the device itself. <b>Cybersecurity</b> protects the information on it. You need both.')
q4 = g.number('Sort each action. Write <b>Physical</b> or <b>Cyber</b>. The first one is done for you.')
g.table(['Action', 'Physical or Cyber?'], [
    ['Keep your Chromebook in its case', 'Physical'],
    ['Lock your screen (Search + L) when you walk away', ''],
    ['Never leave your Chromebook on the bus', ''],
    ['Use a passphrase', ''],
    ['Carry your Chromebook with two hands, lid closed', ''],
    ['Don’t click links in emails from strangers', ''],
], widths=[70, 30], fills={(0, c): GRAY for c in range(2)})
g.question('Pick one physical and one cyber action from the table. What could go wrong if someone skipped each one?',
           'If someone skipped … then … If someone skipped … then …')

g.banner('Part 3 — Rules Protect Everyone')
g.p('Our school has <b>acceptable use</b> rules for its technology. Your teacher will show them to you. They boil down to this: use your own account, be kind, keep it school-appropriate, and take care of the device.')
q6 = g.number('Read each made-up story. Which rule was broken? What could happen next?')
g.table(['Story', 'Rule broken', 'What could happen next'], [
    ['Sam logs in as a friend to “just look” at their grades.', 'Use only your own account.', 'Sam loses Chromebook privileges, and the friend’s private information is exposed.'],
    ['Ava leaves her Chromebook open on a table at lunch, and someone posts a mean message from it.', '', ''],
    ['Leo searches for a violent video during class.', '', ''],
], widths=[40, 25, 35], fills={(0, c): GRAY for c in range(3)})

g.p('<b>Start your Survival Guide.</b> All unit long, you will build a guide for a new student who joins our class in the middle of the year. Today you write the first section.')
g.steps([
    'Go to the <b>Unit 1</b> page on bro.dmcsemail.org. In the <b>Unit project</b> box, click the button to open your <b>New Student Survival Guide</b>.',
    'Find <b>Section 1 — Logging In and Staying Safe</b>.',
    'Write 3 to 5 tips for a new student: how to make a strong passphrase, how to protect the Chromebook, and one school rule to know.',
], start=4)
g.callout('CHECK YOURSELF', checklist=[
    'Section 1 of your Survival Guide has at least 3 tips.',
    'You included one physical security tip and one cybersecurity tip.'])

g.banner('Wrap Up')
g.question('What is the difference between physical security and cybersecurity? Give one example of each from your own life.',
           'Physical security is … for example … Cybersecurity is … for example …', lines=3)

g.callout('BEFORE YOU FINISH', checklist=[
    'Warm-up: Question 1 is answered.',
    'Part 1: Question 2 has a tip from the game. Question 3 has a practice passphrase and why it is strong.',
    'Part 2: Question 4 is sorted. Question 5 explains what could go wrong.',
    'Part 3: Question 6 is filled in. Section 1 of your Survival Guide has your tips.',
    'Wrap Up: Question 7 has an example of each kind of security.'])

g.callout('DONE EARLY?', [
    'Play another Interland land: <b>Reality River</b> (spotting fakes) or <b>Mindful Mountain</b> (sharing with care). What is one thing you learned?'])
g.response('I played … I learned …')

g.build('g6-u1-l2')
