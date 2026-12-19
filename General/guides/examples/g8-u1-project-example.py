# Filled-in EXAMPLE of the Grade 8 · Unit 1 project: Function Library. Build: python3 -I g8-u1-project-example.py
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from example import run_example


class Seq:
    """Fills for several tables with the same header (here: header None). Switches table each time row 0 is asked for."""
    def __init__(self, *tables):
        self.tables, self.i = tables, -1

    def __getitem__(self, r):
        if r == 0:
            self.i += 1
        return self.tables[self.i][r]


X = ['', '', '', '']  # rows already filled in by the guide (worked example)

run_example('g8-u1-project', answers=[
    # 1 Theme
    'Our theme is Emoji. My partner is Maya. We picked it because faces are easy to see on 25 LEDs, and you can tell right away if a function works.',
    # 3 Pseudocode
    'function heartbeat(times, speed)<br>&nbsp;&nbsp;&nbsp;&nbsp;repeat times<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;show the big heart<br>'
    '&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;pause speed<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;show the small heart<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;pause speed',
    # 5 Bug
    'In the face function, we expected face(2) to show the surprised face, but it showed the sad face. We had typed 1 in the second if instead of 2. '
    'We changed only that number, ran face(2) again, and the surprised face showed.',
    # 7 Failed test
    'The test blink(0) failed. We expected nothing to happen, but the face showed once, because we put show face before the repeat. '
    'We moved show face inside the repeat block. When we retested, blink(0) showed nothing and blink(3) still blinked 3 times.',
    # 9 Feedback
    'Your comment for row was easy because it gave an example call, row(2). Your comment for box was confusing because it didn’t say what size means. '
    'One idea: say “size is 1 to 5 LEDs wide.”',
    # 11 Reflection
    'I built the heartbeat function and fixed the blink bug. One choice I made was to give heartbeat a speed parameter, because Maya wanted a slow heartbeat '
    'and I wanted a fast one, and with a parameter both work without a second function. If I had one more day, I would add a function that shows a score with a face.',
    # Done early
    'I picked A. I added celebrate(), which calls face(0) and then heartbeat(3, 200). It worked the first time because both functions were already tested.',
], tables={
    'Function name': [X,
        ['face', 'mood (0 happy, 1 sad, 2 surprised)', 'Shows a face for the mood. Uses if / else if.', 'face(1) shows the sad face.'],
        ['blink', 'times (1 to 9)', 'Shows the happy face, then clears it, that many times. Uses a repeat loop.', 'blink(3) blinks 3 times.'],
        ['heartbeat', 'times, speed (ms)', 'Shows a big heart and a small heart, back and forth.', 'heartbeat(4, 300) beats 4 times.'],
        ['wink', 'none', 'Shows a face with one eye closed for 1 second.', 'wink()']],
    None: Seq(
        [['', 'https://makecode.microbit.org/_Example123abc'],
         ['', '(screenshot of our four functions and the demo)'],
         ['', 'face(mood), blink(times), heartbeat(times, speed), wink()']],
        [['', 'The Shapes library by Ana and Ben'],
         ['', 'https://makecode.microbit.org/_Example456def'],
         ['', 'Button A draws a box that grows from size 1 to 5. Button B draws stripes with row(0), row(2) and row(4).'],
         ['', 'Uses the Shapes library by Ana and Ben']]),
    'Function': [
        ['face', 'face(0)', 'Happy face', 'Happy face', 'Yes'],
        ['face', 'face(2)', 'Surprised face', 'Surprised face (after fix)', 'Yes'],
        ['face', 'face(5)', 'Nothing shows', 'Nothing showed', 'Yes'],
        ['blink', 'blink(3)', 'Blinks 3 times', 'Blinked 3 times', 'Yes'],
        ['blink', 'blink(1)', 'Blinks once', 'Blinked once', 'Yes'],
        ['blink', 'blink(0)', 'Nothing', 'Face showed once, then fixed', 'No, then Yes'],
        ['heartbeat', 'heartbeat(2, 500)', '2 slow beats', '2 slow beats', 'Yes'],
        ['heartbeat', 'heartbeat(5, 100)', '5 fast beats', '5 fast beats', 'Yes'],
        ['heartbeat', 'heartbeat(0, 300)', 'Nothing', 'Nothing', 'Yes'],
        ['wink', 'wink()', 'Wink for 1 second, then clear', 'Wink for 1 second', 'Yes'],
        ['wink', 'wink() twice', 'Two winks', 'Two winks', 'Yes'],
        ['wink', 'wink() then face(0)', 'Wink, then happy face', 'Wink, then happy face', 'Yes']],
    'Visitor': [
        ['Jordan', 'The heartbeat was fun to watch and the speed parameter made sense.', 'Make wink take a parameter for which eye.'],
        ['Ella', 'Every comment had an example call.', 'Add a sleepy face to face(mood).']],
})
