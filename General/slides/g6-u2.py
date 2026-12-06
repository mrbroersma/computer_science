# Grade 6 Unit 2 slides (Algorithms and Flowcharts). Build:
#   <venv with python-pptx>/bin/python -I g6-u2.py <output.pptx>
# Then upload the .pptx to Drive (it converts to Google Slides). Add a lesson here when its guide is built.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from deck import Deck
from pptx.enum.shapes import MSO_SHAPE

DI1 = ('6-8.DI.1', 'Break problems into smaller parts that are easier to follow, test and debug.')
DI4 = ('6-8.DI.4', 'Use flowcharts, diagrams and pseudocode to show algorithms.')
PA2 = ('6-8.PA.2', 'Test and refine programs using a range of test cases.')
WHITE, YELLOW = 'FFFFFF', 'F2C14E'


def setup(n):
    return [f'Open the Lesson {n} page', 'Open your activity guide from the page', 'Sit next to your partner']


def route(fills, labels):
    return lambda d, s, x, y: d.grid(s, x, y, fills, labels=labels)


def flowchart(d, s, x, y):
    d.board(s, x, y)
    cx = x + 1.25
    d.label_box(s, cx - 0.5, y + 0.14, 1.0, 0.32, 'Start', shape=MSO_SHAPE.OVAL)
    d.label_box(s, cx - 0.72, y + 0.62, 1.44, 0.64, 'Raining?', shape=MSO_SHAPE.DIAMOND, fill=YELLOW)
    d.label_box(s, x + 0.12, y + 1.52, 1.05, 0.42, 'Board games', size=10)
    d.label_box(s, x + 1.33, y + 1.52, 1.05, 0.42, 'Soccer', size=10)
    d.label_box(s, cx - 0.5, y + 2.1, 1.0, 0.3, 'End', shape=MSO_SHAPE.OVAL)
    d.arrow(s, cx, y + 0.46, cx, y + 0.62)
    d.arrow(s, cx - 0.5, y + 1.1, x + 0.645, y + 1.52)
    d.arrow(s, cx + 0.5, y + 1.1, x + 1.855, y + 1.52)
    d.arrow(s, x + 0.645, y + 1.94, cx - 0.4, y + 2.13)
    d.arrow(s, x + 1.855, y + 1.94, cx + 0.4, y + 2.13)
    d.text(s, x + 0.1, y + 0.98, 0.5, 0.25, 'Yes', 10, WHITE, bold=True)
    d.text(s, x + 2.0, y + 0.98, 0.45, 0.25, 'No', 10, WHITE, bold=True)


def task_tree(d, s, x, y):
    d.board(s, x, y)
    d.label_box(s, x + 0.15, y + 0.15, 2.2, 0.42, 'Game afternoon', fill=YELLOW, size=12)
    trunk = x + 0.45
    subtasks = ['Choose games', 'Make a sign', 'Set up the gym', 'Clean up']
    for i, t in enumerate(subtasks):
        top = y + 0.75 + i * 0.45
        d.label_box(s, x + 0.75, top, 1.6, 0.36, t)
        d.arrow(s, trunk, top + 0.18, x + 0.75, top + 0.18)
    d.arrow(s, trunk, y + 0.57, trunk, y + 0.75 + 3 * 0.45 + 0.18, head=False)


d = Deck('Grade 6 Computer Science', 2, 'Algorithms and Flowcharts',
         'How do you give instructions a computer can follow exactly?', theme='green')

d.lesson(1, 'Program Your Partner', 'How do you write instructions a robot can follow exactly?', setup(1),
         'A route of commands from START to GOAL, around the blocked square',
         route(['.....', '....G', '....p', '.X..p', 'Spppp'], {(4, 0): 'S', (1, 4): 'G'}),
         'Write precise commands, test them, and fix a bug caused by their order.',
         [DI1, PA2],
         [('algorithm', 'A set of steps for doing a task.'),
          ('command', 'One instruction the robot can follow.'),
          ('sequence', 'The order of the steps.'),
          ('bug', 'A mistake that causes an unexpected result.'),
          ('debugging', 'Finding a bug, fixing it and testing again.')],
         'Why does a robot need more exact instructions than a person?',
         'Lesson 2: Draw the Decision.', build_label='TODAY YOU’LL PROGRAM')

d.lesson(2, 'Draw the Decision', 'How can a diagram show a choice in an algorithm?', setup(2),
         'A recess flowchart with a yes-or-no decision',
         flowchart,
         'Draw a flowchart with a decision, label both paths and trace each one.',
         [DI1, DI4],
         [('flowchart', 'Shapes and arrows that show an algorithm.'),
          ('decision', 'A yes-or-no question, drawn as a diamond.'),
          ('branch', 'A path out of a decision, labeled Yes or No.'),
          ('condition', 'What a decision checks: true or false.')],
         'Where do you make a yes-or-no decision every day?',
         'Lesson 3: Break It Down.', build_label='TODAY YOU’LL DRAW')

d.lesson(3, 'Break It Down', 'How do you solve a problem that’s too big to solve at once?', setup(3),
         'A plan for the 5th grade game afternoon, broken into subtasks',
         task_tree,
         'Break a big task into subtasks, put them in order and write precise steps.',
         [DI1],
         [('decompose', 'Break a big problem into smaller parts.'),
          ('subtask', 'One smaller part of a big task.'),
          ('step', 'One action inside a subtask.'),
          ('order', 'Which subtasks must come before others.')],
         'What big job at home could you break into subtasks?',
         'Lesson 4: Say It Again.', build_label='TODAY YOU’LL PLAN')

d.lesson(4, 'Say It Again', 'How can a short set of instructions do a lot of work?', setup(4),
         'REPEAT 4 [RIGHT UP] climbs the whole staircase',
         route(['...XG', '..Xpp', '.XppX', 'XppX.', 'SpX..'], {(4, 0): 'S', (0, 4): 'G'}),
         'Find steps that repeat and rewrite them as a loop with a repeat count.',
         [DI1, DI4],
         [('loop', 'Instructions that repeat a set of steps.'),
          ('repeat', 'Do the same steps again a set number of times.'),
          ('pattern', 'A group of steps that shows up again and again.'),
          ('efficient', 'Doing the job with fewer instructions.')],
         'What do you do every day that is really a loop?',
         'Lesson 5: Plan Like a Programmer.', build_label='TODAY YOU’LL PROGRAM')

d.save(sys.argv[1] if len(sys.argv) > 1 else 'g6-u2-slides.pptx')
