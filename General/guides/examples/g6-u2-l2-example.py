# Filled-in EXAMPLE of Grade 6 · Unit 2 · Lesson 2: Draw the Decision. Build: python3 -I g6-u2-l2-example.py
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from example import run_example, img_tag

run_example('g6-u2-l2', answers=[
    # 1 Warm-up
    'On a rainy day I could play board games inside. On a dry day I could play soccer on the field.',
    # 2 Flowchart
    img_tag('g6-u2-l2-flowchart.png'),
    # 4 Wrap up
    'When the answer is Yes, the label tells the reader to go to “Play board games inside.” Without the Yes and No labels, '
    'the reader wouldn’t know which arrow to follow, so they might end up playing soccer in the rain.',
    # Done early
    'My new decision is “Is the field open?” and it goes on my No path, after “Is it raining?” '
    'If Yes, I play soccer on the field. If No, I play four square on the blacktop. My partner traced all three paths and each one reached End.',
], tables={'Test': [
    ['', 'Play board games inside, then End', 'Yes'],
    ['', 'Play soccer on the field, then End', 'Yes'],
    ['', 'At first my partner wasn’t sure which arrow was Yes because the label was far from it. I moved the Yes label right next to its arrow.',
     'After the fix, my partner traced it again and went the right way.'],
]})
