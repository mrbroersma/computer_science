# Grade 8 Unit 1 slides (Code Studio). Build:
#   <venv with python-pptx and Pillow>/bin/python -I g8-u1.py <output.pptx>
# Then upload the .pptx to Drive (it converts to Google Slides). Add a lesson here when its guide is built.
# Rebuilt 2026-12-19 for all 14 lessons: Lessons 1-5 match the rewritten guides, lessons with new blocks get a
# "New blocks today" slide (same lists as the Block Guide in bro/cs/grades/g8.js), quizzes are in Google Classroom.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from deck import Deck, leds

# Block pictures: bro/img/blocks/mb-<name>.png (made with General/design/makecode-blocks/render.js).
HERE = os.path.dirname(os.path.abspath(__file__))
PICS = [os.path.normpath(os.path.join(HERE, '../../../../new-site/bro/img/blocks')),
        '/tmp/claude-1000/s/186648336176/scratchpad/u1/img']   # fallback while new pictures aren't published yet


def pic(name):
    for d in PICS:
        p = os.path.join(d, f'mb-{name}.png')
        if os.path.exists(p):
            return p
    raise FileNotFoundError(f'mb-{name}.png')


def blk(name, label, drawer, does):
    return (pic(name), label, drawer, does)


PA1 = ('6-8.PA.1', 'Build programs with loops, ifs and functions.')
PA2 = ('6-8.PA.2', 'Test and refine programs using a range of test cases.')
PA3 = ('6-8.PA.3', 'Use existing code in new programs, and give credit.')
PA4 = ('6-8.PA.4', 'Document programs so they are easy to follow.')
CD1 = ('6-8.CD.1', 'Design projects that combine hardware and software to collect and exchange data.')
CD2 = ('6-8.CD.2', 'Find and fix problems step by step.')
DI1 = ('6-8.DI.1', 'Break a problem into smaller parts that are easier to build and test.')
DI4 = ('6-8.DI.4', 'Use diagrams and pseudocode to show algorithms.')
IC1 = ('6-8.IC.1', 'Use technology and information ethically.')


def setup(n):
    return [f'Open the Lesson {n} page', 'Sign in to MakeCode with Clever', 'Get your pair’s micro:bit and cable']


def project(n):
    return [f'Open the Lesson {n} page', 'Open your Function Library project guide', 'Sit with your project partner']


d = Deck('Grade 8 Computer Science', 1, 'Code Studio',
         'How do programmers avoid writing the same code twice?')

# --- Part 1: patterns and motion -----------------------------------------------------------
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
         'Lesson 2: Loops Inside Loops.',
         blocks=[blk('on-start', 'on start', 'Basic', 'Runs the blocks inside it once, when the micro:bit turns on.'),
                 blk('show-icon', 'show icon', 'Basic', 'Shows a picture you pick, like a heart.'),
                 blk('show-leds', 'show leds', 'Basic', 'Shows your own picture. Click squares on or off.'),
                 blk('plot', 'plot x [ ] y [ ]', 'Led', 'Turns on one LED at (x, y). y goes down.'),
                 blk('unplot', 'unplot x [ ] y [ ]', 'Led', 'Turns off one LED at (x, y).'),
                 blk('on-button', 'on button [A] pressed', 'Input', 'Runs every time the button is pressed.')])

d.lesson(2, 'Loops Inside Loops', 'How can two loops work together to cover a whole grid?', setup(2),
         'A 3 by 3 square from one plot block inside two loops',
         leds(['111..', '111..', '111..', '.....', '.....']),
         'Light a row with one loop, then the whole grid with a loop inside a loop.',
         [PA1, PA2],
         [('loop', 'Blocks that repeat.'),
          ('variable', 'A name for a number that can change.'),
          ('nested loop', 'A loop inside another loop.'),
          ('trace', 'A table that shows what code does, one row each time it repeats.')],
         'Where else could a loop inside a loop save you work?',
         'Lesson 3: Two Conditions at Once.',
         blocks=[blk('for-index', 'for [index] from 0 to [4]', 'Loops', 'Repeats the blocks inside it. index counts 0, 1, 2, 3, 4.'),
                 blk('pause', 'pause (ms) [100]', 'Basic', 'Waits before the next block. 1000 ms is 1 second.')])

d.lesson(3, 'Two Conditions at Once', 'How can a program check more than one thing before it acts?', setup(3),
         'The top row and left column, chosen by a condition',
         leds(['11111', '1....', '1....', '1....', '1....']),
         'Use an if block with or and and to choose which LEDs light.',
         [PA1],
         [('condition', 'A question that is true or false.'),
          ('if block', 'Runs the blocks inside only when the condition is true.'),
          ('or', 'True when at least one part is true.'),
          ('and', 'True only when both parts are true.')],
         'When would a school rule need AND instead of OR?',
         'Lesson 4: Make It Move.',
         blocks=[blk('if-then', 'if [true] then', 'Logic', 'Runs the blocks inside it only when the condition is true.'),
                 blk('compare', '[0] = [0]', 'Logic', 'Asks if two numbers are equal. Click = to pick < or >.'),
                 blk('or-and', '[ ] or [ ]', 'Logic', 'Joins two conditions. Click or to pick and.')])

d.lesson(4, 'Make It Move', 'How do variables turn a picture into an animation?', setup(4),
         'A dot that slides across the screen and wraps around',
         leds(['.....', '.....', '3321.', '.....', '.....']),
         'Use a variable to animate a dot, make it wrap around and set its speed.',
         [PA1, PA2],
         [('animation', 'Pictures shown fast, one after another.'),
          ('frame', 'One picture in an animation.'),
          ('forever', 'Repeats the blocks inside it again and again.'),
          ('> (greater than)', 'Asks if the first number is bigger.')],
         'How could you make the dot bounce instead of wrap?',
         'Lesson 5: Buttons and Choices.',
         blocks=[blk('forever', 'forever', 'Basic', 'Repeats the blocks inside it. Each time is one frame.'),
                 blk('set-var', 'set [x] to [0]', 'Variables', 'Puts a number in a variable.'),
                 blk('change-var', 'change [x] by [1]', 'Variables', 'Adds to a variable.'),
                 blk('clear-screen', 'clear screen', 'Basic › … more', 'Turns off every LED.'),
                 blk('greater', '[x] > [4]', 'Logic', 'The = block with > picked. Is the first number bigger?')])

d.lesson(5, 'Buttons and Choices', 'How can a program react to what the user does?', setup(5),
         'Buttons that switch the picture and change the speed',
         leds(['.1.1.', '11111', '11111', '.111.', '..1..']),
         'Use buttons to change a variable, and if/else to show what it says.',
         [PA1, CD1],
         [('state', 'What a program remembers right now, kept in a variable.'),
          ('event', 'Something that happens that a program can respond to.'),
          ('if/else', 'Runs the top part if true, the else part if false.')],
         'What else could a button change in a program?',
         'Quiz 1 on Lessons 1 to 5. Study the Unit 1 study guide.',
         blocks=[blk('if-else', 'if [ ] then … else', 'Logic', 'Runs the top part if the condition is true, and the else part if it is false.')])

d.quiz('Quiz 1', 'Covers Lessons 1 to 5',
       'Open Quiz 1 in Google Classroom. You can submit once.')

# --- Part 2: bugs and functions ------------------------------------------------------------
d.lesson(6, 'Find the Bug', 'How do programmers find a mistake they can’t see?', setup(6),
         'Three broken programs, found and fixed, with a bug log',
         leds(['1111.', '.....', '.....', '.....', '.....']),
         'Use a debugging routine to find and fix three bugs, one change at a time.',
         [PA2, CD2],
         [('bug', 'A mistake in a program.'),
          ('debug', 'Find and fix a bug.'),
          ('off-by-one', 'A loop that runs one time too few or too many.'),
          ('bug log', 'A table of each bug and how you fixed it.')],
         'What will you do first the next time your code doesn’t work?',
         'Lesson 7: Write It Once.')

d.lesson(7, 'Write It Once', 'Why do programmers turn repeated code into a function?', setup(7),
         'One function that draws a box, called from two buttons',
         leds(['.....', '.111.', '.1.1.', '.111.', '.....']),
         'Turn repeated blocks into a function and call it from two places.',
         [PA1, DI1],
         [('function', 'A named group of blocks you can run by its name.'),
          ('define', 'Make the function: give it a name and its blocks.'),
          ('call', 'Run the function by using its name.')],
         'Where in real life do you give one name to a set of steps?',
         'Lesson 8: Functions That Take Input.',
         blocks=[blk('function', 'function [doSomething]', 'Advanced › Functions', 'Holds a group of blocks under one name. Make it with Make a Function…'),
                 blk('call', 'call [doSomething]', 'Advanced › Functions', 'Runs every block inside the function.')])

d.lesson(8, 'Functions That Take Input', 'How can one function draw something different every time?', setup(8),
         'One function that draws any row you ask for',
         leds(['11111', '.....', '11111', '.....', '11111']),
         'Give a function a parameter, then call it with different values.',
         [PA1],
         [('parameter', 'A blank in a function that gets filled in when you call it.'),
          ('argument', 'The value you put in the blank when you call it.'),
          ('value', 'A number, like 0, 2 or 4.')],
         'How is a parameter like a blank on a form?',
         'Quiz 2 on Lessons 6 to 8. Study the Unit 1 study guide.',
         blocks=[blk('function-param', 'function [drawRow] (y)', 'Advanced › Functions', 'A function with a parameter. Inside, y is whatever number the call sends.'),
                 blk('call-param', 'call [drawRow] [2]', 'Advanced › Functions', 'Runs the function with y = 2. Change the number to draw a different row.')])

d.quiz('Quiz 2', 'Covers Lessons 6 to 8',
       'Open Quiz 2 in Google Classroom. You can submit once.')

# --- Part 3: Function Library project ------------------------------------------------------
d.lesson(9, 'Plan the Library', 'What makes a function easy for someone else to use?', project(9),
         'A plan for 3 or 4 functions on one theme',
         leds(['.....', '.1.1.', '.....', '1...1', '.111.']),
         'Plan 3 or 4 functions: their names, parameters and an example call.',
         [DI1, DI4],
         [('library', 'A set of functions on one theme that others can use.'),
          ('pseudocode', 'Plain-language steps that look like code.'),
          ('plan', 'What you’ll build, written down before you build it.')],
         'What makes a function name easy to understand?',
         'Lesson 10: Build the Library.', build_label='PROJECT · DAY 1')

d.lesson(10, 'Build the Library', 'How do you turn a plan into working functions?', project(10),
         'Working functions, each with a comment',
         leds(['11111', '1...1', '1...1', '1...1', '11111']),
         'Build each planned function, test it right away and add a comment.',
         [PA1, PA4, CD2],
         [('comment', 'A note on a block that explains it.'),
          ('documentation', 'Notes that show someone how to use your code.'),
          ('test', 'Run code to check it does what you planned.')],
         'Which function was hardest to build, and why?',
         'Lesson 11: Test the Library.', build_label='PROJECT · DAY 2')

d.lesson(11, 'Test the Library', 'How do you know a function works for every input?', project(11),
         'A test table with edge cases, and every failure fixed',
         leds(['1...1', '.....', '..1..', '.....', '1...1']),
         'Test every function with normal values and edge cases, then fix what failed.',
         [PA2],
         [('test case', 'One input you try, and what should happen.'),
          ('expected', 'What should happen.'),
          ('actual', 'What really happened.'),
          ('edge case', 'An input at the very edge, like 0 or 4.')],
         'Why test with 0 and 4, not just 2?',
         'Lesson 12: Swap and Credit.', build_label='PROJECT · DAY 3')

d.lesson(12, 'Swap and Credit', 'How do programmers build on each other’s code fairly?', project(12),
         'A new program built with another pair’s library',
         leds(['.1.1.', '11111', '11111', '.111.', '..1..']),
         'Use another pair’s library from its comments alone, and give them credit.',
         [PA3, IC1, PA4],
         [('reuse', 'Use code someone else wrote in your own program.'),
          ('attribution', 'Saying who made the code you used.'),
          ('credit', 'Naming the people whose work you used.'),
          ('feedback', 'Helpful comments on someone’s work.')],
         'Why should programmers credit code they reuse?',
         'Lesson 13: Same Program, Typed Code.', build_label='PROJECT · DAY 4')

d.lesson(13, 'Same Program, Typed Code', 'What changes, and what stays the same, when blocks become text?', setup(13),
         'Your Lesson 4 program, read and changed as JavaScript',
         leds(['.....', '.....', '3321.', '.....', '.....']),
         'Switch a program to JavaScript, match blocks to lines and edit the text.',
         [PA1],
         [('JavaScript', 'A typed programming language. MakeCode can show your blocks in it.'),
          ('typed code', 'A program written as text instead of blocks.'),
          ('syntax', 'The spelling and punctuation rules of a typed language.')],
         'What stayed the same when your blocks became text?',
         'Quiz 3 on Lessons 9 to 13. Study the Unit 1 study guide.')

d.quiz('Quiz 3', 'Covers Lessons 9 to 13',
       'Open Quiz 3 in Google Classroom. You can submit once.')

d.lesson(14, 'Library Showcase', 'What makes a library worth sharing?', project(14),
         'Your library, its tests and the swap program, shown to the class',
         leds(['..1..', '..1..', '11111', '.111.', '.1.1.']),
         'Demo your library, show one test and one fixed bug, and reflect.',
         [PA4, PA2],
         [('demo', 'Showing how your program works while it runs.'),
          ('reflection', 'Thinking back on what worked and what you’d change.')],
         'What would you add to your library next?',
         'Unit 2: Machines That Learn.', build_label='PROJECT · DAY 5')

d.save(sys.argv[1] if len(sys.argv) > 1 else 'g8-u1-slides.pptx')
