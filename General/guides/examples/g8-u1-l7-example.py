# Filled-in EXAMPLE of Grade 8 · Unit 1 · Lesson 7: Write It Once. Build: python3 -I g8-u1-l7-example.py
# The screenshot uses bro/img/blocks/g8-l7-bigbox.png (published with the guide's pictures).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from example import run_example

SHOT = '<img src="https://bro.dmcsemail.org/img/blocks/g8-l7-bigbox.png" width="320">'

run_example('g8-u1-l7', answers=[
    # 1 Warm-up
    'An easier way would be to write the 5 steps down once on a card, then hand the card to each friend. Or I could tell them all at the same time.',
    # 6 Wrap Up
    'I defined flashBox by making a function and putting show leds, pause 500 and clear screen inside it. I called it from on button A pressed and on button B pressed. One function is better because when I changed the box, I changed it in one place and both buttons got the new square. With copies, I might forget one and make a bug.',
    # Done Early
    'I picked B. I put for index from 0 to 2 around the blocks in flashBox. Now both buttons flash the square three times, and I only changed one place.',
], tables={
    'Question': [
        ['', 'show leds (the box), pause (ms) 500 and clear screen'],
        ['', '2, once in button A and once in button B'],
        ['', '1, only inside flashBox'],
    ],
    'Button': [
        ['', 'The box flashed, went away, and then a heart showed.'],
        ['', 'The same box flashed, then a smiley showed.'],
    ],
    '': [
        ['', 'I think both buttons will flash the big square, because they both call flashBox.'],
        ['', 'A flashed the big square then showed the heart. B flashed the big square then showed the smiley.'],
        ['', 'One place, the show leds inside flashBox.'],
    ],
    None: [
        ['', 'https://makecode.microbit.org/S98765-43210-98765-43210'],
        ['', SHOT],
    ],
})
