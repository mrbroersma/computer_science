# Grade 6 · Unit 2 · Lesson 9: Troubleshoot Like a Tech. Build: python3 -I g6-u2-l9.py
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from guide import Guide

GRAY = ('#F1F2F4', '#6B7280')

g = Guide('Troubleshoot Like a Tech', 6, 2, 'Algorithms and Flowcharts', 9,
          'How do tech support people find the problem so fast?', 'green')

g.callout('HOW THIS WORKS', [
    'You and your partner work through this guide in order. Keep the <b>Lesson 9</b> page of bro.dmcsemail.org open in another tab. It tells you when to check your answers.',
    'Partner A reads each step out loud. Switch readers at the start of each Part. Each of you types your own answers in your own copy of this guide.',
    'Your teacher can see this guide while you work. It saves by itself, so there is nothing to turn in.',
    'Stuck? 1) Reread the step. 2) Ask your partner. 3) Check the Lesson 9 page. 4) Raise your hand.'])

g.callout('📌 QUICK REVIEW — study this page for the quiz',
          big='Start with the symptom. Ask yes-or-no questions until you find the cause.',
          lines=['What to know:'], bullets=[
    'A <b>help desk</b> is the team people call when their technology isn’t working.',
    'The <b>symptom</b> is what you see (“no sound”). The <b>cause</b> is why it happens (“the volume is muted”). One symptom can have many causes.',
    'A <b>decision tree</b> is a flowchart of yes-or-no questions that narrows down the cause. It checks the easiest and most likely causes first.'])

g.key_words([
    ('help desk', 'The people who help others fix technology problems.', 'The school’s tech office'),
    ('symptom', 'What you notice that tells you something is wrong.', '“The video has no sound”'),
    ('cause', 'The reason the problem is happening.', 'The Chromebook is muted'),
    ('decision tree', 'A flowchart of yes-or-no questions that leads to the cause of a problem.', 'Is it muted? → Are headphones plugged in? → …'),
])

g.banner('Warm-up — Call the Help Desk')
g.question('A friend says, “My Chromebook won’t connect to the internet.” What is the very first question you would ask them? Why that one first?',
           'I would first ask… because…')

g.banner('Read This First — Symptom, Then Cause')
g.p('A help desk tech hears a <b>symptom</b>, like “there’s no sound.” They don’t guess. They know one symptom can have many <b>causes</b>:')
g.table(['Symptom', 'Possible causes'], [
    ['<b>No sound from a video</b>', 'The Chromebook is muted · The video is muted · Headphones are plugged in · The tab is muted'],
], widths=[30, 70])
g.p('So they use a <b>decision tree</b>: a flowchart of yes-or-no questions. Each answer rules out some causes, until only one is left. They put the <b>easiest</b> and <b>most likely</b> checks first, so most problems get fixed in the first question or two.')
g.callout('THE BIG IDEA', big='Easy and likely checks first. Each answer rules something out.')

g.banner('Part 1 — Symptom or Cause?')
g.number('Write <b>Symptom</b> or <b>Cause</b> for each one. The first one is done for you.')
q2 = g.q
g.table(['Statement', 'Symptom or cause?'], [
    ['“The screen is black.”', 'Symptom'],
    ['The battery is at 0%.', ''],
    ['“My Doc says View only.”', ''],
    ['The file was shared with Viewer access.', ''],
    ['“The keyboard types the wrong letters.”', ''],
    ['The keyboard language was changed by accident.', ''],
], widths=[70, 30], fills={(0, c): GRAY for c in range(2)})

g.banner('Part 2 — Use a Decision Tree')
g.p('Here is a help desk’s decision tree for the symptom <b>“A website won’t load.”</b>')
g.table(['Question', 'If Yes', 'If No'], [
    ['<b>A.</b> Is the Wi-Fi icon showing bars?', 'Go to B', 'End 1: Turn Wi-Fi on and reconnect'],
    ['<b>B.</b> Do other websites load?', 'Go to C', 'End 2: Restart the Chromebook'],
    ['<b>C.</b> Is the address spelled right?', 'End 3: The site may be blocked. Tell the teacher.', 'End 4: Fix the spelling'],
], widths=[38, 32, 30])
g.number('Use the decision tree for each help desk ticket. Write the path and the fix.')
g.table(['Ticket', 'Path (letters and answers)', 'Fix (ending)'], [
    ['<i>Example: “No sites load, and the Wi-Fi icon is empty.”</i>', '<i>A: No</i>', '<i>End 1: Turn Wi-Fi on</i>'],
    ['“Wi-Fi has bars. Google works, but goggle.cmo doesn’t.”', '', ''],
    ['“Wi-Fi has bars, but nothing loads, not even Google.”', '', ''],
    ['“Wi-Fi has bars, other sites work, and I spelled it right.”', '', ''],
], widths=[44, 28, 28])
g.question('Why does this tree ask about Wi-Fi <b>first</b>, before the spelling?',
           'It asks about Wi-Fi first because…')
g.callout('LOCK IN, THEN CHECK', [
    f'Agree with your partner on Questions {q2} to {g.q} before you check. Then open the Lesson 9 page and click <b>Check: Help Desk Tickets</b>. Don’t erase your answers. Fix anything you missed with a short note.'])

g.banner('Part 3 — Build a Tree and Play Help Desk')
g.p('Now you build a small decision tree for the symptom <b>“No sound from a video.”</b>')
g.steps([
    'Look at the four causes in Read This First. Decide which check is easiest and most likely. That one goes first.',
    'Fill in the table below: one question for each cause, in order. Each No leads to the next question. Each Yes leads to a fix.',
    '<b>Play help desk.</b> Your partner secretly picks one of the four causes. You ask the questions from your tree, in order. Your partner answers only Yes or No. Did you find the cause?',
    'Switch roles and play again with your partner’s tree.',
])
g.number('My “No sound” decision tree.')
g.table(['Question (yes or no)', 'If Yes (the fix)', 'If No'], [
    ['<b>A.</b>', '', 'Go to B'],
    ['<b>B.</b>', '', 'Go to C'],
    ['<b>C.</b>', '', 'Go to D'],
    ['<b>D.</b>', '', 'End: Call the help desk'],
], widths=[45, 30, 25])
g.question('When you played help desk, how many questions did it take to find the cause? Would a different order have been faster?',
           'It took … questions. A different order would / wouldn’t be faster because…')

g.banner('Wrap Up')
g.question('Answer the lesson question: How do tech support people find the problem so fast? Use the words symptom, cause and decision tree.',
           'They start with the… Then they use a… to find the…', lines=3)

g.callout('HEADS UP', [
    'Next class you start the <b>Help Desk Flowchart</b> project. You will pick a Chromebook problem and draw a decision tree like the one you made today, but bigger.'])

g.callout('BEFORE YOU FINISH', checklist=[
    'Warm-up: Question 1 is answered.',
    'Part 1: Question 2 has Symptom or Cause for every statement.',
    'Part 2: Question 3 has the path and fix for all three tickets. Question 4 is answered, and you opened the check.',
    'Part 3: Question 5 has four questions in order. Question 6 is answered after playing help desk.',
    'Wrap Up: Question 7 uses all three words.'])

g.callout('DONE EARLY?', [
    'Make a decision tree in words for another symptom: <b>“My Chromebook won’t turn on.”</b> List at least three questions, easiest first.'])
g.response('A. … B. … C. …')

g.build('g6-u2-l9')
