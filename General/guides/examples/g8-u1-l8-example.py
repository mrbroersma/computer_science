# Filled-in EXAMPLE of Grade 8 · Unit 1 · Lesson 8: Functions That Take Input. Build: python3 -I g8-u1-l8-example.py
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from example import run_example

PIC = '<img src="https://bro.dmcsemail.org/img/blocks/g8-l8-dot.png" width="320">'
run_example('g8-u1-l8', answers=[
    # 1 Warm-up
    'A car wash does the same steps every time, but changes when I tell it which wash I want, like basic or deluxe. '
    'A microwave is the same: it always heats, but I tell it how many minutes.',
    # 5 Wrap up
    'In drawRow, the parameter is y. It’s the blank on the function block. The argument is the number I put in the call. '
    'When I call drawRow [4], the argument is 4, so y becomes 4 and the loop lights the bottom row. The parameter keeps the same name, '
    'but the argument can be different every time I call it.',
    # Done early
    'I picked A. I made drawColumn (x) with a for loop that plots x [x] y [index]. I called drawColumn [0] and drawColumn [4] in on start, '
    'and both side columns lit up.',
], tables={
    'The call': [
        ['', '', 'The top row lit: all 5 LEDs across the top.'],
        ['', 'The bottom row: (0, 4) to (4, 4)', 'The bottom row lit.'],
        ['', 'The middle row: (0, 2) to (4, 2)', 'The middle row lit, just like I predicted.'],
    ],
    'Button': [
        ['', '', '', 'The dot lit at (1, 3): second from the left, fourth row down.'],
        ['', '', '(3, 1)', 'The dot moved to (3, 1): fourth from the left, second row down. The first dot went away.'],
    ],
    None: [
        ['', 'https://makecode.microbit.org/_example (the Builder’s share link goes here)'],
        ['', PIC],
    ],
})
