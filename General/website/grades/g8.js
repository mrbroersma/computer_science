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
            big: "A loop repeats. A loop inside a loop can cover a whole grid.",
            text: [
              "A <b>loop</b> repeats the blocks inside it. <b>for index from 0 to 4</b> repeats 5 times. <b>index</b> is a <b>variable</b>, a name for a number that changes: it is 0 the first time, then 1, 2, 3 and 4. Putting index in a plot block, like plot x [index] y [0], lights a whole row with one block.",
              "A <b>nested loop</b> is a loop inside another loop. The inner loop counts all the way from 0 to 4 before the outer loop goes up by 1, like a clock's minute hand going all the way around before the hour hand moves. An outer loop for y and an inner loop for x light all 25 LEDs. A <b>trace</b> is a table that shows what the code does, one row each time it repeats.",
              "To check a trace, use MakeCode's <b>Debug mode</b>. Click the bug button under the simulator, then click <b>Step</b>. The program runs one block at a time, the next block gets a yellow outline, and the Variables list shows what each variable is right now."
            ],
            words: [
              ["loop", "Blocks that repeat.", "for index from 0 to 4 repeats 5 times"],
              ["variable", "A name for a number that can change.", "index is 0, then 1, then 2…"],
              ["nested loop", "A loop inside another loop.", "a for x loop inside a for y loop"],
              ["trace", "A table that shows what code does, one row each time it repeats.", "1st time: index = 0, LED (0, 0)"]
            ]
          },
          resources: [{ title: 'MakeCode for micro:bit', url: 'https://makecode.microbit.org', text: 'Parts 1 to 3: build your loops and watch the order the LEDs light on your micro:bit.' }, { title: 'How to Trace Code (slides)', url: 'https://docs.google.com/presentation/d/1G1_PQAa7ke2XoSc4yf39sLA8XARC6IwZmV-Oi_byWG4/edit?usp=sharing', text: 'New to tracing? Look through these before Question 2.' }, CODE_COACH],
          plan: ['Warm-up: 25 Squares', 'Read This First: What Is a Loop?', 'Part 1: One Loop', 'Part 2: A Loop Inside a Loop', 'Part 3: Change the Size', 'Wrap Up'],
          checks: [{
            label: 'Check: Nested Order', when: 'after Question 4',
            html: '<table><tr><th>Order</th><th>y</th><th>x</th><th>LED</th></tr><tr><td>1st</td><td>0</td><td>0</td><td>(0, 0)</td></tr><tr><td>2nd</td><td>0</td><td>1</td><td>(1, 0)</td></tr><tr><td>3rd</td><td>0</td><td>2</td><td>(2, 0)</td></tr><tr><td>4th</td><td>0</td><td>3</td><td>(3, 0)</td></tr><tr><td>5th</td><td>0</td><td>4</td><td>(4, 0)</td></tr><tr><td>6th</td><td>1</td><td>0</td><td>(0, 1)</td></tr><tr><td>7th</td><td>1</td><td>1</td><td>(1, 1)</td></tr></table><p>y stays 0 while x counts 0 to 4. That lights the top row, left to right. Then y goes up to 1, and x starts over at 0. So the LEDs light <b>row by row</b>, like reading a page.</p>'
          }],
          finish: [
            'Warm-up: Question 1 is answered.',
            'Part 1: Question 2 has your trace. Question 3 says what shape the LEDs made.',
            'Part 2: Question 4 has your trace, and you opened the check. Question 5 says if your trace matched.',
            'Part 3: Question 6 has what lit up, your share link and your screenshot.',
            'Wrap Up: Question 7 uses the words outer loop and inner loop.'
          ]
        },
        {
          n: 3, title: 'Two Conditions at Once', key: 'g8-u1-l3', status: 'ready',
          q: 'How can a program check more than one thing before it acts?',
          review: {
            big: "The loop visits every LED. The if block decides which ones light.",
            text: [
              "A <b>condition</b> is a question that is either true or false, like x = 0. An <b>if block</b> holds a condition. It runs the blocks inside it only when the condition is true. You put an if block inside your Lesson 2 nested loop. The loop still visits all 25 LEDs, but only the ones where the condition is true light up. With if y = 4, only the bottom row lit.",
              "You can join two conditions into one. <b>or</b> is true when at least one part is true, so x = 0 or y = 0 lit the top row and the left column. <b>and</b> is true only when both parts are true, so x = 0 and y = 0 lit only the corner (0, 0)."
            ],
            words: [
              ["condition", "A question that is either true or false.", "x = 0 is true at (0, 3)"],
              ["if block", "Runs the blocks inside it only when the condition is true.", "if x = 0 then plot"],
              ["or", "True when at least one part is true.", "x = 0 or y = 0 is true at (0, 2)"],
              ["and", "True only when both parts are true.", "x = 0 and y = 0 is true only at (0, 0)"]
            ]
          },
          resources: [{ title: 'MakeCode for micro:bit', url: 'https://makecode.microbit.org', text: 'Parts 1 and 2: add an if block to your nested loop, then join two conditions with or and and.' }, CODE_COACH],
          plan: ['Warm-up: Recess Rule', 'Read This First: What Is a Condition?', 'Part 1: One Condition', 'Part 2: Two Conditions: or, and', 'Wrap Up'],
          checks: [{
            label: 'Check: One Condition', when: 'after Question 2',
            html: '<table><tr><th>Point</th><th>Is y = 4 true?</th><th>Does it light?</th></tr><tr><td>(2, 4)</td><td>true</td><td>yes</td></tr><tr><td>(4, 0)</td><td>false</td><td>no</td></tr><tr><td>(0, 4)</td><td>true</td><td>yes</td></tr><tr><td>(3, 3)</td><td>false</td><td>no</td></tr><tr><td>(4, 4)</td><td>true</td><td>yes</td></tr></table><p>Every LED where y is 4 lights. That is the <b>bottom row</b>. Remember, y counts <b>down</b>, so y = 4 is the bottom.</p>'
          }, {
            label: 'Check: Or and And', when: 'after Question 4',
            html: '<table><tr><th>Point</th><th>x = 0 or y = 0</th><th>x = 0 and y = 0</th></tr><tr><td>(0, 2)</td><td>true</td><td>false</td></tr><tr><td>(3, 0)</td><td>true</td><td>false</td></tr><tr><td>(0, 0)</td><td>true</td><td>true</td></tr><tr><td>(2, 2)</td><td>false</td><td>false</td></tr></table><p><b>or</b> needs at least one part true. <b>and</b> needs both parts true. The only point where both are true is (0, 0).</p>'
          }],
          finish: [
            'Warm-up: Question 1 is answered.',
            'Part 1: Question 2 has true or false for every point, and you opened the check. Question 3 says what shape lit up.',
            'Part 2: Question 4 has true or false for every point, and you opened the check. Question 5 has what lit up, your share link and your screenshot.',
            'Wrap Up: Question 6 explains or and and with a point from your program.'
          ]
        },
        {
          n: 4, title: "Make It Move", key: 'g8-u1-l4', status: 'ready',
          q: "How do variables turn a picture into an animation?",
          review: {
            big: "Change a variable a little each frame, and the picture moves.",
            text: [
              "An <b>animation</b> is many pictures, called <b>frames</b>, shown fast, one after another. Each time through the <b>forever</b> loop is one frame: clear the screen, plot the dot at x, pause, then change x by 1. The dot moves one LED to the right each frame.",
              "The LEDs only go from 0 to 4, so once x reached 5 the dot ran off the edge. <b>if x &gt; 4 then set x to 0</b> sends it back to the left. <b>&gt;</b> means greater than. The pause sets the speed: a short pause is fast, and a long pause is slow. In Debug mode, you watched x reach 5 and then go back to 0."
            ],
            words: [
              ["animation", "Pictures shown fast, one after another, so something looks like it moves.", "A dot sliding across the micro:bit"],
              ["frame", "One picture in an animation.", "Frame 3 shows the dot at (2, 2)"],
              ["forever", "A loop that repeats the blocks inside it again and again, until you turn it off.", "Each time through forever is one frame"],
              ["&gt; (greater than)", "Asks if the first number is bigger than the second.", "5 &gt; 4 is true. 3 &gt; 4 is false."]
            ]
          },
          resources: [{ title: 'MakeCode for micro:bit', url: 'https://makecode.microbit.org', text: "Parts 1 to 3: build the moving dot, make it wrap, and try different speeds on your micro:bit." }, CODE_COACH],
          plan: ["Warm-up: Flipbooks", "Read This First: Frames", "Part 1: Make the Dot Move", "Part 2: Wrap Around", "Part 3: Fast or Slow", "Wrap Up"],
          checks: [{
            label: "Check: Frames", when: "after Question 2",
            html: "<table><tr><th>Frame</th><th>x</th><th>LED</th></tr><tr><td>1</td><td>0</td><td>(0, 2)</td></tr><tr><td>2</td><td>1</td><td>(1, 2)</td></tr><tr><td>3</td><td>2</td><td>(2, 2)</td></tr><tr><td>4</td><td>3</td><td>(3, 2)</td></tr><tr><td>5</td><td>4</td><td>(4, 2)</td></tr><tr><td>6</td><td>5</td><td>None</td></tr><tr><td>7</td><td>6</td><td>None</td></tr></table><p>Frames 6 and 7 show <b>nothing</b>. x keeps going up, but there is no column 5 or 6, so the dot is off the grid. It never comes back. Part 2 fixes that.</p>"
          }, {
            label: "Check: Wrap Around", when: "after Question 4",
            html: "<table><tr><th>Frame</th><th>x</th><th>LED</th></tr><tr><td>5</td><td>4</td><td>(4, 2)</td></tr><tr><td>6</td><td>0</td><td>(0, 2)</td></tr><tr><td>7</td><td>1</td><td>(1, 2)</td></tr><tr><td>8</td><td>2</td><td>(2, 2)</td></tr></table><p>At the end of frame 5, x changes to 5. Is 5 &gt; 4? True, so the if block sets x to 0. The dot starts over on the left.</p><p>If your dot skips a column, check where the if block is. It should come after <b>change x by 1</b>.</p>"
          }],
          finish: [
            "Warm-up: Question 1 is answered.",
            "Part 1: Question 2 has x and the LED for all 7 frames, and you opened the check. Question 3 says what happened at the edge.",
            "Part 2: Question 4 has your trace, and you opened the check. Question 5 says what happened on the micro:bit and in Debug mode.",
            "Part 3: Question 6 has your speed test, your share link and your screenshot.",
            "Wrap Up: Question 7 uses the words variable and frame."
          ]
        },
        {
          n: 5, title: "Buttons and Choices", key: 'g8-u1-l5', status: 'ready',
          q: "How can a program react to what the user does?",
          review: {
            big: "Buttons change the state. The forever loop shows what the state says.",
            text: [
              "A program’s <b>state</b> is what it remembers right now, kept in a variable. In your L5 Choices program, the variable mode was the state. The button <b>events</b> didn’t draw anything. They only changed mode. The forever loop checked mode again and again.",
              "An <b>if/else</b> block runs the top part when its condition is true, and the <b>else</b> part when it is false. If mode = 0, the heart showed. Otherwise, the smiley showed. Then you put a speed variable in the pause block, so button A slowed your Lesson 4 dot down and button B sped it up."
            ],
            words: [
              ["state", "What a program remembers right now, kept in a variable.", "mode is 1, so the smiley shows"],
              ["event", "Something that happens that a program can respond to.", "on button B pressed"],
              ["if/else", "Runs the top part if the condition is true. Runs the else part if it is false.", "if mode = 0 show a heart, else show a smiley"]
            ]
          },
          resources: [{ title: 'MakeCode for micro:bit', url: 'https://makecode.microbit.org', text: "Parts 1 and 2: make buttons change a variable, then use one to control your Lesson 4 dot." }, CODE_COACH],
          plan: ["Warm-up: Remember My Choice", "Read This First: Remember a Choice", "Part 1: Remember a Choice", "Part 2: Control the Speed", "Wrap Up"],
          checks: [{
            label: "Check: Mode Trace", when: "after Question 2",
            html: "<table><tr><th>What happens</th><th>mode</th><th>Picture</th></tr><tr><td>The program starts</td><td>0</td><td>Heart</td></tr><tr><td>Press B</td><td>1</td><td>Smiley</td></tr><tr><td>Press B again</td><td>1</td><td>Smiley</td></tr><tr><td>Press A</td><td>0</td><td>Heart</td></tr><tr><td>Press B</td><td>1</td><td>Smiley</td></tr></table><p>Pressing B twice doesn’t change anything the second time: mode is already 1. The buttons only set the state. The forever loop’s if/else picks the picture.</p>"
          }, {
            label: "Check: Speed Controls", when: "after Question 4",
            html: "<table><tr><th>Event</th><th>speed becomes</th><th>What you see</th></tr><tr><td>The program starts</td><td>200</td><td>The dot moves at the Lesson 4 speed</td></tr><tr><td>Press A</td><td>500</td><td>The dot slows down</td></tr><tr><td>Press B</td><td>50</td><td>The dot speeds up</td></tr></table><p>If the speed never changes, check the pause block. It must hold the round <b>speed</b> variable, not a number.</p>"
          }],
          finish: [
            "Warm-up: Question 1 is answered.",
            "Part 1: Question 2 has mode and the picture for every row, and you opened the check. Question 3 says if the real micro:bit matched.",
            "Part 2: Question 4 has what each button did, your share link and your screenshot, and you opened the check.",
            "Wrap Up: Question 5 explains what speed remembers, what changes it and how forever uses it."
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
