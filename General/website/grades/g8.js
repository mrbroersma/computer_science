// Grade 8. Loaded by index.html after course.js. Edit this file to change Grade 8.
// Lesson fields are described at the top of grades/g6.js.

// Gemini Gems students use (setup and instructions: the "Grade 8 Gems" Doc in the 8th Grade folder).
// Paste each Gem's share link here. A Gem with no link is left off the lesson pages.
const GEMS = {
  codeCoach: 'https://gemini.google.com/gem/1CmchnOaaaxyI_02aLLqc-FaThxbaoseF?usp=sharing'   // Code Coach: Unit 1 hints and quizzes
};
const CODE_COACH = { title: 'Code Coach (Gemini Gem)', url: GEMS.codeCoach, text: 'Hints and practice. It won’t write your code for you.' };

SITE.grades.push({
  n: 8,
  title: 'Grade 8 Computer Science',
  question: 'Can we build something that solves a real problem at our school?',
  intro: [
    'Eighth grade puts it all together. You will write programs that use functions and loops inside loops, train a machine learning model and build it into an app, connect apps to a micro:bit, and spend the last third of the semester building a working device that solves a real problem at our school.',
    'You will use micro:bits, MakeCode and Code.org, and you will take a first look at typed code, which gets you ready for Python in CFDA.'
  ],
  units: [
    {
      n: 1, title: 'Code Studio', theme: 'blue',
      slides: 'https://docs.google.com/presentation/d/1SfdfdJba-I_8z1zzPyj0gJTezZGITQA31Dq2TX-fgYA/edit?usp=sharing',
      question: 'How do programmers avoid writing the same code twice?',
      blurb: 'Draw patterns and animations on the micro:bit with loops inside loops, conditions that check more than one thing, and functions that take parameters. Then build a function library another team can use.',
      quizzes: [{ key: 'g8-u1-quiz1', title: 'Quiz 1', text: 'Covers Lessons 1 to 5: coordinates, loops, conditions, animation and button events.' }],
      project: { key: 'g8-u1-project', title: 'Function Library', status: 'soon',
        text: 'Your team builds and documents a small library of micro:bit functions, tests it, and then builds a program with another team’s library and gives them credit.' },
      lessons: [
        {
          n: 1, title: 'Hello, micro:bit', key: 'g8-u1-l1', status: 'ready',
          q: 'How does a micro:bit know which light to turn on?',
          review: {
            big: "Every LED has an address: (x, y).",
            text: [
              "You met the micro:bit and MakeCode. The micro:bit has 25 <b>LEDs</b> in a 5 by 5 grid, and every LED has a <b>coordinate</b> (x, y). x counts across from 0 on the left to 4 on the right. y counts <b>down</b> from 0 at the top to 4 at the bottom, the opposite of a math graph. So (0, 0) is the top-left corner and (4, 4) is the bottom-right.",
              "You also programmed the buttons. Pressing a button is an <b>input</b>, lighting LEDs is an <b>output</b>, and “on button A pressed” is an <b>event</b>: the code inside it runs every time that event happens."
            ],
            words: [
              ["coordinate", "A pair of numbers (x, y) that gives the position of one LED.", "(4, 0) is the top-right LED"],
              ["LED", "A tiny light. The micro:bit has 25 of them.", "plot x 2 y 2 turns on the center LED"],
              ["input", "Information that goes into a device.", "Pressing button A"],
              ["output", "What a device does or shows.", "A heart on the LEDs"],
              ["event", "Something that happens that a program can respond to.", "on button A pressed"]
            ]
          },
          resources: [{ title: 'MakeCode for micro:bit', url: 'https://makecode.microbit.org', text: 'Sign in with Clever. Every Part: build and test your program in the simulator, then download it to your micro:bit.' }, CODE_COACH],
          plan: ['Warm-up: Millions of Lights', 'Read This First: Addresses for Lights', 'Part 1: Meet MakeCode', 'Part 2: Plot by Address', 'Part 3: Buttons', 'Wrap Up'],
          checks: [{
            label: 'Check: Plot by Address', when: 'after Question 4',
            html: '<p>(0, 0), (4, 0), (0, 4), (4, 4) and (2, 2) light <b>the four corners and the center</b>, like the five on a die.</p><p>One smiley that works: eyes at <b>(1, 1)</b> and <b>(3, 1)</b>, mouth at <b>(0, 3), (1, 4), (2, 4), (3, 4), (4, 3)</b>. Yours can be different. Check that y gets bigger as you go <b>down</b>: the mouth has bigger y values than the eyes.</p>'
          }],
          finish: [
            'Warm-up: Question 1 is answered.',
            'Part 1: Question 2 explains what changed and why. Question 3 says whether the real micro:bit matched.',
            'Part 2: Question 4 has your prediction, the result and your smiley coordinates, and you opened the check. Question 5 has your Code Coach quiz score.',
            'Part 3: Question 6 has your share link, a screenshot and what happened on the real micro:bit.',
            'Wrap Up: Question 7 names an input, an output and an event.'
          ]
        },
        {
          n: 2, title: 'Loops Inside Loops', key: 'g8-u1-l2', status: 'ready',
          q: 'How can two loops work together to cover a whole grid?',
          review: {
            big: "The inner loop runs all the way through for every step of the outer loop.",
            text: [
              "You used a <b>for loop</b>. <b>for index from 0 to 4</b> runs 5 times, and its <b>counter</b>, index, goes 0, 1, 2, 3, 4. Index is just the name MakeCode gives that <b>variable</b>, a named box that holds a number. It means “which time through the loop is this?” Putting the counter in a plot block, like plot x index y 0, lights a whole row with one block.",
              "Then you put one loop inside another to make a <b>nested loop</b>. The inner loop runs all the way through for every step of the outer loop, so an outer loop for y and an inner loop for x visit all 25 LEDs (5 × 5 = 25). To <b>trace</b> a loop, pretend to be the micro:bit: write one row each time the plot block runs, with each variable’s value and the LED it lights. In a nested loop, the inner loop (x) counts all the way 0 to 4 before the outer loop (y) goes up by 1, like a clock’s minute hand going all the way around before the hour hand moves."
            ],
            words: [
              ["loop", "Blocks that repeat.", "repeat 4 times"],
              ["variable", "A named box that holds a value, like a number. The value can change.", "index holds 0, then 1, then 2…"],
              ["counter", "A variable a for loop changes each time it repeats. MakeCode names it index, but you can rename it.", "index goes 0, 1, 2, 3, 4"],
              ["nested loop", "A loop inside another loop.", "for y … inside it, for x …"],
              ["trace", "Follow code step by step and write down what happens.", "y = 0, x = 0 → plot (0, 0); y = 0, x = 1 → plot (1, 0)"]
            ]
          },
          resources: [{ title: 'MakeCode for micro:bit', url: 'https://makecode.microbit.org', text: 'Parts 1 to 3: build your loops and watch the order the LEDs light on your micro:bit.' }, CODE_COACH],
          plan: ['Warm-up: 25 Squares', 'Read This First: Counting Loops', 'Part 1: One Loop, One Row', 'Part 2: Predict the Order', 'Part 3: Make a Pattern', 'Wrap Up'],
          checks: [{
            label: 'Check: Nested Order', when: 'after Questions 3 and 4',
            html: '<table><tr><th>Order</th><th>y</th><th>x</th><th>LED</th></tr><tr><td>1</td><td>0</td><td>0</td><td>(0, 0)</td></tr><tr><td>2</td><td>0</td><td>1</td><td>(1, 0)</td></tr><tr><td>3</td><td>0</td><td>2</td><td>(2, 0)</td></tr><tr><td>4</td><td>0</td><td>3</td><td>(3, 0)</td></tr><tr><td>5</td><td>0</td><td>4</td><td>(4, 0)</td></tr><tr><td>6</td><td>1</td><td>0</td><td>(0, 1)</td></tr><tr><td>7</td><td>1</td><td>1</td><td>(1, 1)</td></tr></table><p>With y outside, the LEDs light <b>row by row</b>, left to right, like reading a page. The inner loop (x) finishes a whole row before y changes.</p><p>Swap them so x is outside, and they light <b>column by column</b>, top to bottom. Same 25 LEDs, different order.</p>'
          }],
          finish: [
            'Warm-up: Question 1 is answered.',
            'Part 1: Question 2 has the plot blocks for the middle column and bottom row.',
            'Part 2: Questions 3 and 4 have your trace and prediction, and you opened the check.',
            'Part 2: Question 5 has the Code Coach loop, your trace and whether you were right.',
            'Part 3: Question 6 has your share link and screenshot.',
            'Wrap Up: Question 7 uses the words outer loop and inner loop.'
          ]
        },
        {
          n: 3, title: 'Two Conditions at Once', key: 'g8-u1-l3', status: 'ready',
          q: 'How can a program check more than one thing before it acts?',
          review: {
            big: "The loop visits every LED. The condition decides which ones light.",
            text: [
              "You put an <b>if</b> block inside your nested loop. The loop visits every LED, and the <b>condition</b> decides which ones light. A condition is a question that is either true or false, like x = 0.",
              "A <b>compound condition</b> joins conditions. <b>and</b> is true only when both parts are true. <b>or</b> is true when at least one part is true. <b>not</b> flips true and false. To test a condition, try points that should light and points that shouldn’t."
            ],
            words: [
              ["condition", "A question that is true or false.", "x = 0"],
              ["compound condition", "Two or more conditions joined with and, or, or not.", "x = 0 or y = 0"],
              ["and", "True only when both conditions are true.", "x = 0 and y = 0 is true only at (0, 0)"],
              ["or", "True when at least one condition is true.", "x = 0 or y = 0 is true on the whole left column and top row"],
              ["not", "Flips a condition: true becomes false, false becomes true.", "not (x = 2) is true everywhere except column 2"]
            ]
          },
          resources: [{ title: 'MakeCode for micro:bit', url: 'https://makecode.microbit.org', text: 'Parts 2 and 3: add conditions to your nested loop to draw a border, a diagonal and a checkerboard.' }, CODE_COACH],
          plan: ['Warm-up: School Rules', 'Read This First: and, or, not', 'Part 1: Predict', 'Part 2: Draw a Border', 'Part 3: Diagonal and Checkerboard', 'Wrap Up'],
          checks: [{
            label: 'Check: True or False', when: 'after Question 2',
            html: '<table><tr><th>Point</th><th>x = 0 or y = 0</th><th>x = 0 and y = 0</th><th>x = y</th><th>not (y = 4)</th></tr><tr><td>(0, 3)</td><td>T</td><td>F</td><td>F</td><td>T</td></tr><tr><td>(2, 2)</td><td>F</td><td>F</td><td>T</td><td>T</td></tr><tr><td>(0, 0)</td><td>T</td><td>T</td><td>T</td><td>T</td></tr><tr><td>(4, 4)</td><td>F</td><td>F</td><td>T</td><td>F</td></tr><tr><td>(3, 1)</td><td>F</td><td>F</td><td>F</td><td>T</td></tr></table><p><b>and</b> needs both parts true, so it was only true at (0, 0). <b>or</b> needs just one. <b>not</b> flips the answer: (4, 4) is the only point where y = 4, so it is the only F in that column.</p>'
          }, {
            label: 'Check: Pattern Conditions', when: 'after Question 4',
            html: '<p><b>Diagonal:</b> <code>x = y</code>. It lights (0, 0), (1, 1), (2, 2), (3, 3), (4, 4). (1, 2) should not light.</p><p><b>Checkerboard:</b> <code>remainder of (x + y) ÷ 2 = 0</code>. It lights (0, 0), (1, 1), (2, 0) and every square where x + y is even. (1, 0) should not light. If you used <code>= 1</code> instead, you drew the other checkerboard, which is also right.</p><p>Your blocks might be arranged differently. If your test points come out the way the table says, your condition works.</p>'
          }],
          finish: [
            'Warm-up: Question 1 has a rule with AND or OR.',
            'Part 1: Question 2 has T or F for every box, checked.',
            'Part 2: Question 3 has all four test results for your border.',
            'Part 3: Question 4 has both conditions, test points, your share link and a screenshot, and you opened the check. Question 5 says how you used the Gem.',
            'Wrap Up: Question 6 uses an example from your program.'
          ]
        },
        {
          n: 4, title: "Make It Move", key: 'g8-u1-l4', status: 'ready',
          q: "How do variables turn a picture into an animation?",
          review: {
            big: "An animation is frames shown one after another. A variable remembers where the picture is.",
            text: [
              "You made a dot move. A <b>variable</b> named x stores the dot’s column. Each time through the forever loop is one <b>frame</b>: clear the screen, plot the dot at x, <b>pause</b>, then change x by 1. Change a variable a little each frame, and the picture moves. That’s an <b>animation</b>.",
              "The grid only goes from 0 to 4, so once x reaches 5 the dot disappears. <b>if x &gt; 4 then set x to 0</b> makes it wrap back to the left edge. The pause sets the speed: a short pause is fast, a long pause is slow."
            ],
            words: [
              ["variable", "A named place to store a value that can change.", "x starts at 0 and goes up by 1 each frame"],
              ["animation", "Pictures shown one after another so something looks like it’s moving.", "A dot sliding across the micro:bit"],
              ["frame", "One picture in an animation.", "Frame 3 shows the dot at (2, 2)"],
              ["pause", "Waits a number of milliseconds before the next block runs.", "pause 200 waits one fifth of a second"]
            ]
          },
          resources: [{ title: 'MakeCode for micro:bit', url: 'https://makecode.microbit.org', text: "Parts 2 and 3: build the moving dot, make it wrap, and try different speeds on your micro:bit." }, CODE_COACH],
          plan: ["Warm-up: Flipbooks", "Read This First: Frames and Variables", "Part 1: Predict the Frames", "Part 2: Make It Move", "Part 3: Speed and Direction", "Wrap Up"],
          checks: [{
            label: "Check: Frames", when: "after Question 2",
            html: "<table><tr><th>Frame</th><th>x</th><th>LED</th></tr><tr><td>1</td><td>0</td><td>(0, 2)</td></tr><tr><td>2</td><td>1</td><td>(1, 2)</td></tr><tr><td>3</td><td>2</td><td>(2, 2)</td></tr><tr><td>4</td><td>3</td><td>(3, 2)</td></tr><tr><td>5</td><td>4</td><td>(4, 2)</td></tr><tr><td>6</td><td>5</td><td>None</td></tr><tr><td>7</td><td>6</td><td>None</td></tr></table><p>Frames 6 and 7 show <b>nothing</b>. x keeps going up, but there is no column 5 or 6, so the dot is off the grid. Without a fix it never comes back. That’s what Part 2 fixes.</p>"
          }, {
            label: "Check: Wrap Around", when: "after Question 3",
            html: "<p><b>Before the fix:</b> the dot crossed once and disappeared, because x kept growing past 4 and the grid has no LED there.</p><p><b>The fix:</b> at the end of the forever loop, <code>if x &gt; 4 then set x to 0</code>. <code>if x = 5</code> also works. Now x goes 0, 1, 2, 3, 4, 0, 1, … and the dot keeps crossing.</p><p>If your dot skips column 0 or column 4, check where the if block is. It should come after <b>change x by 1</b>.</p>"
          }],
          finish: [
            "Warm-up: Question 1 is answered.",
            "Part 1: Question 2 has x and the LED for all 7 frames, and you opened the check.",
            "Part 2: Question 3 explains what happened before and after the fix, and you opened the check.",
            "Part 3: Questions 4 and 5 have your speed test, share link and screenshot. Question 6 has your Code Coach practice.",
            "Wrap Up: Question 7 uses the words variable, frame and pause."
          ]
        },
        {
          n: 5, title: "Buttons and Choices", key: 'g8-u1-l5', status: 'ready',
          q: "How can a program react to what the user does?",
          review: {
            big: "Events change the state. The forever loop shows whatever the state says.",
            text: [
              "You split a program into two jobs. <b>Event handlers</b> like <b>on button A pressed</b> and <b>on shake</b> run when something happens, and all they do is change a variable. That variable is the program’s <b>state</b>: what it remembers right now, like which picture to show or how fast to go.",
              "The forever loop reads the state and acts on it. <b>if/else</b> picks between two actions: if mode = 0 show a heart, else show a smiley. Shaking is noticed by a <b>sensor</b>, the accelerometer, which feels movement."
            ],
            words: [
              ["event handler", "Blocks that run when an event happens.", "on button A pressed → set mode to 0"],
              ["if/else", "Runs one set of blocks if a condition is true, and the other set if it is false.", "if mode = 0 show heart, else show smiley"],
              ["state", "What a program remembers right now, stored in a variable.", "mode is 1, so the smiley shows"],
              ["sensor", "A part that measures something in the world.", "The accelerometer feels a shake"]
            ]
          },
          resources: [{ title: 'MakeCode for micro:bit', url: 'https://makecode.microbit.org', text: "Parts 2 and 3: build button and shake events that change a variable, and test them on your micro:bit." }, CODE_COACH],
          plan: ["Warm-up: Remember My Choice", "Read This First: Events and State", "Part 1: Predict the State", "Part 2: Build It", "Part 3: Change an Animation While It Runs", "Wrap Up"],
          checks: [{
            label: "Check: Mode Trace", when: "after Question 2",
            html: "<table><tr><th>What happens</th><th>mode</th><th>Picture</th></tr><tr><td>The program starts</td><td>0</td><td>Heart</td></tr><tr><td>Press B</td><td>1</td><td>Smiley</td></tr><tr><td>Press B again</td><td>1</td><td>Smiley</td></tr><tr><td>Press A</td><td>0</td><td>Heart</td></tr><tr><td>Press B</td><td>1</td><td>Smiley</td></tr></table><p>Pressing B twice doesn’t change anything the second time: mode is already 1. The buttons only set the state. The forever loop’s if/else decides the picture.</p>"
          }, {
            label: "Check: Speed Controls", when: "after Question 4",
            html: "<table><tr><th>Event</th><th>Variable</th><th>What you see</th></tr><tr><td>Press A</td><td>speed = 500</td><td>The dot slows down</td></tr><tr><td>Press B</td><td>speed = 50</td><td>The dot speeds up</td></tr><tr><td>Shake</td><td>x = 0</td><td>The dot jumps back to the left edge and keeps going</td></tr></table><p>If the speed never changes, check the pause block: it must hold the round <b>speed</b> variable, not a number.</p>"
          }],
          finish: [
            "Warm-up: Question 1 is answered.",
            "Part 1: Question 2 has mode and the picture for every row, and you opened the check.",
            "Part 2: Question 3 says whether the real micro:bit matched.",
            "Part 3: Question 4 has all three events, your share link and a screenshot, and you opened the check. Question 5 has your Code Coach quiz.",
            "Wrap Up: Question 6 explains what the variable remembers and what changes it."
          ]
        },
        { n: 6, title: 'Find the Bug', key: 'g8-u1-l6', status: 'soon', q: 'How do programmers find a mistake they can’t see?' },
        { n: 7, title: 'Write It Once', key: 'g8-u1-l7', status: 'soon', q: 'Why do programmers turn repeated code into a function?' },
        { n: 8, title: 'Functions That Take Input', key: 'g8-u1-l8', status: 'soon', q: 'How can one function draw something different every time?' },
        { n: 9, title: 'Plan the Library', key: 'g8-u1-l9', status: 'soon', q: 'What makes a function easy for someone else to use?' },
        { n: 10, title: 'Build the Library', key: 'g8-u1-l10', status: 'soon', q: 'How do you turn a plan into working functions?' },
        { n: 11, title: 'Test the Library', key: 'g8-u1-l11', status: 'soon', q: 'How do you know a function works for every input?' },
        { n: 12, title: 'Swap and Credit', key: 'g8-u1-l12', status: 'soon', q: 'How do programmers build on each other’s code fairly?' },
        { n: 13, title: 'Same Program, Typed Code', key: 'g8-u1-l13', status: 'soon', q: 'What changes, and what stays the same, when blocks become text?' },
        { n: 14, title: 'Library Showcase', key: 'g8-u1-l14', status: 'soon', q: 'What makes a library worth sharing?' }
      ]
    },
    {
      n: 2, title: 'Machines That Learn', theme: 'purple',
      question: 'How can a machine learn to recognize something, and who might it get wrong?',
      blurb: 'Train a machine learning model in Code.org’s AI Lab on data your team collects, build it into an app, and find out who it works for and who it gets wrong.',
      project: { key: 'g8-u2-project', title: 'Machine Learning App', status: 'soon',
        text: 'An app built around a model your team trained, tested on people and data it hasn’t seen.' },
      lessons: []
    },
    {
      n: 3, title: 'Apps with Devices', theme: 'teal',
      question: 'How can an app and a device work together?',
      blurb: 'Program apps in Code.org App Lab that use the micro:bit’s buttons, lights and sensors, then design an app and device together for a specific user.',
      project: null,
      lessons: []
    },
    {
      n: 4, title: 'Capstone: Smart School Device', theme: 'orange',
      question: 'Can we build a device that solves a real problem at our school?',
      blurb: 'Survey the people who have a real problem at school, plan with flowcharts and pseudocode, build a micro:bit device that senses something and sends data, test it with real users and improve it. The semester ends with a showcase for teachers and staff.',
      project: { key: 'g8-u4-project', title: 'Smart School Device', status: 'soon',
        text: 'Your team’s working device, its test plan and troubleshooting log, and a demo at the showcase.' },
      lessons: []
    }
  ],
  grading: [
    ['Unit projects', '45%', 'Four projects, each graded with a rubric. The capstone counts the most.'],
    ['Activity guides', '30%', 'Your daily activity guide for each lesson'],
    ['Quizzes and checkpoints', '25%', 'Short quizzes about every five lessons, and capstone milestones such as the survey, plan, prototype and user test']
  ],
  needs: ['Your charged Chromebook, every day', 'Your school Google account', 'Your class Code.org account, which your teacher sets up for you', 'A willingness to try things, get them wrong and try again'],
  ai: 'You will not use AI chatbots in this course. In Unit 2 you will train your own machine learning model in Code.org’s AI Lab, build it into an app, and test who it works for and who it fails. In CFDA you will learn how AI tools like Gemini work and use them in every unit.'
});
