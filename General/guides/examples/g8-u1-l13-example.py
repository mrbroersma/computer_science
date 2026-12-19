# Filled-in EXAMPLE of Grade 8 · Unit 1 · Lesson 13: Same Program, Typed Code. Build: python3 -I g8-u1-l13-example.py
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from example import run_example

M = lambda s: f'<span style="font-family:Courier New">{s}</span>'
PIC = '<img src="https://bro.dmcsemail.org/img/blocks/g8-l13-column.png" width="300">'
run_example('g8-u1-l13', answers=[
    # 1 Warm-up
    'What stays the same is the story: the characters and what happens to them. What changes is the words and how the sentences are put together.',
    # 3 Braces
    'I think { and } show where the inside of forever and if starts and stops. Everything between them runs inside that block, '
    'like the blocks tucked inside the forever block.',
    # 5 Wrap up
    'Two things that stayed the same: the loop still repeats everything inside forever, and the if still checks x > 4 and sets x back to 0. '
    'One thing that changed: I had to type exact punctuation, like ( ) and commas, instead of snapping blocks together.',
    # Done early
    'I picked A. I changed Heart to Ghost in JavaScript. When I clicked Blocks, the show icon block showed a ghost instead of a heart, '
    'and the micro:bit showed the ghost when mode was 0.',
], tables={
    'Block': [
        ['', ''],
        ['', M('basic.clearScreen()')],
        ['', M('led.plot(x, 2)')],
        ['', M('basic.pause(200)')],
        ['', M('x += 1')],
        ['', M('if (x > 4) {')],
    ],
    'What I typed': [
        ['', '', ''],
        ['', 'The plot block says plot x [2] y [x].', 'The dot moves down the middle column instead of across the middle row.'],
        ['', '', 'A red squiggly line showed at the end of the pause line. When I put the ) back, it went away.'],
    ],
    None: [
        ['', 'https://makecode.microbit.org/_example (the Builder’s share link goes here)'],
        ['', PIC],
    ],
})
