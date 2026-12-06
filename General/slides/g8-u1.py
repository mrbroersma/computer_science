# Grade 8 Unit 1 slides (Code Studio). Build:
#   <venv with python-pptx>/bin/python -I g8-u1.py <output.pptx>
# Then upload the .pptx to Drive (it converts to Google Slides). Add a lesson here when its guide is built.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from deck import Deck, leds

PA1 = ('6-8.PA.1', 'Design and develop programs with loops, conditions, variables and functions.')
PA2 = ('6-8.PA.2', 'Test and refine programs using a range of test cases.')
CD1 = ('6-8.CD.1', 'Design projects that combine hardware and software to collect and exchange data.')
DI4 = ('6-8.DI.4', 'Use diagrams and pseudocode to show algorithms.')


def setup(n):
    return [f'Open the Lesson {n} page', 'Sign in to MakeCode with Clever', 'Get your pair’s micro:bit and cable']


d = Deck('Grade 8 Computer Science', 1, 'Code Studio',
         'How do programmers avoid writing the same code twice?')

d.lesson(1, 'Hello, micro:bit', 'How does a micro:bit know which light to turn on?', setup(1),
         'A smiley drawn LED by LED, and buttons that switch pictures',
         leds(['.....', '.1.1.', '.....', '1...1', '.111.']),
         'Light any LED by its (x, y) address and make the buttons show pictures.',
         [CD1, PA1],
         [('coordinate', 'A pair (x, y) that gives an LED’s position.'),
          ('LED', 'A tiny light. The micro:bit has 25.'),
          ('input', 'Information that goes into a device.'),
          ('output', 'What a device does or shows.'),
          ('event', 'Something a program can respond to.')],
         'Where else does a computer need an exact address?',
         'Lesson 2: Loops Inside Loops.')

d.lesson(2, 'Loops Inside Loops', 'How can two loops work together to cover a whole grid?', setup(2),
         'A 3 by 3 square from one plot block inside two loops',
         leds(['.....', '.111.', '.111.', '.111.', '.....']),
         'Light all 25 LEDs with one plot block inside two loops, and trace the order.',
         [PA1, DI4],
         [('loop', 'Blocks that repeat.'),
          ('counter', 'A variable a for loop changes each time.'),
          ('nested loop', 'A loop inside another loop.'),
          ('trace', 'Follow code step by step and write it down.')],
         'Where else could a loop inside a loop save you work?',
         'Lesson 3: Two Conditions at Once.')

d.lesson(3, 'Two Conditions at Once', 'How can a program check more than one thing before it acts?', setup(3),
         'A border, a diagonal and a checkerboard, all from conditions',
         leds(['1.1.1', '.1.1.', '1.1.1', '.1.1.', '1.1.1']),
         'Use and, or and not to light a border, a diagonal and a checkerboard.',
         [PA1, PA2],
         [('condition', 'A question that is true or false.'),
          ('compound condition', 'Conditions joined with and, or or not.'),
          ('and', 'True only when both are true.'),
          ('or', 'True when at least one is true.'),
          ('not', 'Flips true to false, and false to true.')],
         'When would a school rule need AND instead of OR?',
         'Lesson 4: Make It Move.')

d.lesson(4, 'Make It Move', 'How do variables turn a picture into an animation?', setup(4),
         'A dot that slides across the screen and wraps around',
         leds(['.....', '.....', '3321.', '.....', '.....']),
         'Use a variable to animate a dot, make it wrap around and set its speed.',
         [PA1, PA2],
         [('variable', 'A named place to store a value that changes.'),
          ('animation', 'Pictures shown one after another.'),
          ('frame', 'One picture in an animation.'),
          ('pause', 'Waits before the next block runs.')],
         'How could you make the dot bounce instead of wrap?',
         'Lesson 5: Buttons and Choices.')

d.lesson(5, 'Buttons and Choices', 'How can a program react to what the user does?', setup(5),
         'Buttons that switch the picture and change the speed',
         leds(['.1.1.', '11111', '11111', '.111.', '..1..']),
         'Use button and shake events to change what the micro:bit shows.',
         [PA1, CD1],
         [('event handler', 'Blocks that run when an event happens.'),
          ('if/else', 'Runs one set of blocks or the other.'),
          ('state', 'What a program remembers right now.'),
          ('sensor', 'A part that measures something in the world.')],
         'What else could a button or a shake control?',
         'Quiz 1 on Lessons 1 to 5. Study the Unit 1 study guide.')

d.quiz('Quiz 1', 'Covers Lessons 1 to 5',
       'Click Start Quiz 1 on the Unit 1 page of the class website. You can submit once.')

d.save(sys.argv[1] if len(sys.argv) > 1 else 'g8-u1-slides.pptx')
