# Grade 6 · Unit 1 · Lesson 1: Welcome to Computer Science. Build: python3 -I g6-u1-l1.py
# Plan: Grade 6 Unit 1 Overview (Doc 1PUbMOREbkE8Nhy3dQJpNdHnGHWhh4yXLEeuamPHS_4k).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from guide import Guide

GRAY = ('#F1F2F4', '#6B7280')

g = Guide('Welcome to Computer Science', 6, 1, 'Digital Launch', 1,
          'What is computer science, anyway?', 'blue')

g.callout('HOW THIS WORKS', [
    'You and your partner work through this guide in order. Keep the <b>Lesson 1</b> page of bro.dmcsemail.org open in another tab.',
    'Partner A reads each step out loud. Switch readers at the start of each Part. Each of you types your own answers in your own copy of this guide.',
    'Your teacher can see this guide while you work. It saves by itself, so there is nothing to turn in.',
    'Stuck? 1) Reread the step. 2) Ask your partner. 3) Check the Lesson 1 page. 4) Raise your hand.'])

g.callout('📌 QUICK REVIEW — study this page for the quiz',
          big='Computer science is about how computers work and how we use them to solve problems.',
          lines=['What to know:'], bullets=[
    'A <b>computing device</b> takes in information, works with it and gives something back.',
    'Your activity guide lives in Google Drive. The guide button on the lesson page always opens <b>your same copy</b>.',
    'Typing is measured in <b>words per minute</b> (speed) and <b>accuracy</b> (how many keys were right).'])

g.key_words([
    ('computer science', 'The study of computers and how to use them to solve problems.', 'Writing a program for a game'),
    ('computing device', 'A machine that takes in information, works with it and gives something back.', 'A phone, a Chromebook, a smart TV'),
    ('words per minute', 'How many words you type in one minute. WPM for short.', '25 WPM'),
    ('accuracy', 'How many of the keys you pressed were correct, as a percent.', '94% accuracy'),
])

g.banner('Warm-up — Computers Everywhere')
g.question('List three things you used a computer for this week. (A phone, a game system and a TV can all count!)',
           '1) … 2) … 3) …')

g.banner('Read This First — What Is Computer Science?')
g.p('<b>Computer science</b> is the study of computers and how we use them to solve problems. Computer scientists build apps, games, websites, robots and much more.')
g.p('A <b>computing device</b> is any machine that does three things:')
g.table(['1. Input', '2. Processing', '3. Output'], [
    ['It takes in information.', 'It works with that information.', 'It gives something back.'],
    ['You tap “Play” on a game.', 'The game figures out what to show.', 'The game starts on the screen.'],
], widths=[33, 34, 33])
g.p('If a machine does all three, it is a computing device. A light switch only turns a light on and off. It doesn’t work with information, so it isn’t one.')
g.callout('THE BIG IDEA', big='Computers are everywhere. Computer science is how they get their instructions.')

g.banner('Part 1 — Is It a Computing Device?')
g.callout('WORKED EXAMPLE', ['Here is how to decide. Ask: does it take in information, work with it and give something back?'])
g.table(['Thing', 'Computing device?', 'Why'], [
    ['Microwave', 'Yes', 'You type a time (input). It counts down (processing). It beeps and stops (output).'],
], widths=[25, 20, 55], fills={(0, c): GRAY for c in range(3)})
q2 = g.number('Now you decide for each thing. Write Yes or No, and say why.')
g.table(['Thing', 'Computing device?', 'Why'], [
    ['Calculator', '', ''],
    ['Pencil', '', ''],
    ['Smart watch', '', ''],
    ['Car', '', ''],
    ['Book', '', ''],
], widths=[25, 20, 55])
g.question('Which one was the hardest to decide? What made it hard?',
           'The hardest one was … because …')

g.banner('Part 2 — Get Back to Your Guide')
g.p('This guide is <b>your copy</b>. It is saved in Google Drive. When you leave, you need to know how to get back to it.')
g.steps([
    'Look at the top of this tab. The name of this file starts with your name. That is how you know it is your copy.',
    'Close this tab. (Don’t worry. Your work is saved.)',
    'Go to the tab with the Lesson 1 page on it. If you closed it, go to <b>bro.dmcsemail.org</b>, then click <b>6th Grade CS</b>, then <b>Unit 1</b>, then <b>Lesson 1</b>.',
    'Click the guide button again. Your same copy opens, with your answers still in it.',
])
g.question('Did your answers from Part 1 come back? How do you know it is your copy and not a new one?',
           'My answers … I know it is my copy because …')

g.banner('Part 3 — Typing Check')
g.p('Typing fast and correctly saves time all year. Today you find your starting point, called a <b>baseline</b>. Don’t worry about your score. You will try again at the end of the unit.')
g.steps([
    'Open a new tab and go to <b>monkeytype.com</b>.',
    'In the bar above the words, click <b>time</b>, then <b>60</b>.',
    'Put your fingers on the keyboard. Start typing the words you see. The timer starts when you type.',
    'When the minute is up, look at your results. <b>wpm</b> is your words per minute. <b>acc</b> is your accuracy.',
    'Write your numbers in the table below. Then close the monkeytype tab.',
], start=5)
g.number('My typing baseline.')
g.table(['', 'My number'], [
    ['<b>Words per minute (wpm)</b>', ''],
    ['<b>Accuracy (acc)</b>', ''],
    ['<b>My goal for the end of the year (wpm)</b>', ''],
], widths=[50, 50])
g.callout('CHECK YOURSELF', checklist=[
    'You wrote both numbers from monkeytype.',
    'Your goal is higher than your baseline, but not impossible. Adding 5 to 10 wpm is a good goal.'])

g.banner('Wrap Up')
g.question('In your own words, what is computer science? Give one example of a computing device and explain its input, processing and output.',
           'Computer science is … One computing device is … Its input is … It processes … Its output is …', lines=3)

g.callout('BEFORE YOU FINISH', checklist=[
    'Warm-up: Question 1 lists three things.',
    'Part 1: Question 2 has Yes or No and a reason for all five things. Question 3 is answered.',
    'Part 2: Question 4 explains how you know this is your copy.',
    'Part 3: Question 5 has your wpm, accuracy and goal.',
    'Wrap Up: Question 6 uses input, processing and output.'])

g.callout('DONE EARLY?', [
    'Go back to monkeytype and take the 60-second test two more times. Did your speed or your accuracy change more? Write your best numbers below.'])
g.response('My best try: … wpm, … accuracy. What changed most was …')

g.build('g6-u1-l1')
