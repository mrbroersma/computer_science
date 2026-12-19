# Filled-in EXAMPLE of Grade 8 · Unit 1 · Lesson 6: Find the Bug. Build: python3 -I g8-u1-l6-example.py
# The screenshot uses bro/img/blocks/g8-l6-bug3-fixed.png (published with the guide's pictures).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from example import run_example

SHOT = '<img src="https://bro.dmcsemail.org/img/blocks/g8-l6-bug3-fixed.png" width="260">'

run_example('g8-u1-l6', answers=[
    # 1 Warm-up
    'First I would read the recipe again and check each step against what I did. Then I would make one small batch and change only one thing, like the amount of butter, so I would know which step caused the flat cookies.',
    # 5 Wrap Up
    'The step that helped most was Compare. On Bug 3, the dot just sat at (1, 2). When I compared that to the goal, I saw x never changed, and Debug mode showed x stuck at 1. That pointed me right to change x by 1 being in on start.',
    # Done Early
    'I picked A. I added if x > 4 then set x to 0 at the end of forever. Now the dot slides across and comes back on the left, just like Lesson 4.',
], tables={
    'Step': [
        ['', 'I predicted all 5 top LEDs would light, because the goal said so.'],
        ['', 'Only 4 lit: (0, 0) to (3, 0). (4, 0) on the right stayed off.'],
        ['', 'I changed the 3 in for index from 0 to 3 to a 4.'],
        ['', 'Yes. All 5 lit in the simulator and on our real micro:bit.'],
    ],
    'Bug': [
        ['', '', '', '', ''],
        ['', 'Only the middle LED, (2, 0)', 'Two LEDs lit: (3, 0) and (4, 0)', 'Changed > to = so it says index = 2', 'Yes'],
        ['', 'A dot sliding to the right', 'The dot sat still at (1, 2)', 'Moved change x by 1 from on start into forever, under pause', 'Yes'],
    ],
    None: [
        ['', 'https://makecode.microbit.org/S12345-67890-12345-67890'],
        ['', SHOT],
        ['', 'The dot slid across the middle row from left to right, then went off the right edge.'],
    ],
})
