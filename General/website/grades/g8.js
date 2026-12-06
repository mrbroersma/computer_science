// Grade 8. Loaded by index.html after course.js. Edit this file to change Grade 8.
// Lesson fields are described at the top of grades/g6.js.

// Gemini Gems students use (setup and instructions: the "Grade 8 Gems" Doc in the 8th Grade folder).
// Paste each Gem's share link here. A Gem with no link is left off the lesson pages.
const GEMS = {
  codeCoach: ''   // Code Coach: Unit 1 hints and quizzes
};
const CODE_COACH = { title: 'Code Coach (Gemini Gem)', url: GEMS.codeCoach, text: 'Hints and practice. It won’t write your code for you.' };

SITE.grades.push({
  n: 8,
  title: 'Grade 8 Computer Science',
  facts: 'One semester · Four days a week · About 72 meetings',
  question: 'Can we build something that solves a real problem at our school?',
  intro: [
    'Eighth grade puts it all together. You will write programs that use functions and loops inside loops, train a machine learning model and build it into an app, connect apps to a micro:bit, and spend the last third of the semester building a working device that solves a real problem at our school.',
    'You will use micro:bits, MakeCode and Code.org, and you will take a first look at typed code, which gets you ready for Python in CFDA.'
  ],
  units: [
    {
      n: 1, title: 'Code Studio', theme: 'blue', length: '14 meetings',
      question: 'How do programmers avoid writing the same code twice?',
      blurb: 'Draw patterns and animations on the micro:bit with loops inside loops, conditions that check more than one thing, and functions that take parameters. Then build a function library another team can use.',
      project: { key: 'g8-u1-project', title: 'Function Library', status: 'soon',
        text: 'Your team builds and documents a small library of micro:bit functions, tests it, and then builds a program with another team’s library and gives them credit.' },
      lessons: [
        {
          n: 1, title: 'Hello, micro:bit', key: 'g8-u1-l1', status: 'ready',
          q: 'How does a micro:bit know which light to turn on?',
          resources: [{ title: 'MakeCode for micro:bit', url: 'https://makecode.microbit.org', text: 'Every Part: build and test your program in the simulator, then download it to your micro:bit.' }, CODE_COACH],
          plan: ['Warm-up: Millions of Lights', 'Read This First: Addresses for Lights', 'Part 1: Meet MakeCode', 'Part 2: Plot by Address', 'Part 3: Buttons', 'Wrap Up'],
          checks: [{
            label: 'Check: Plot by Address', when: 'after Question 3',
            html: '<p>(0, 0), (4, 0), (0, 4), (4, 4) and (2, 2) light <b>the four corners and the center</b>, like the five on a die.</p><p>One smiley that works: eyes at <b>(1, 1)</b> and <b>(3, 1)</b>, mouth at <b>(0, 3), (1, 4), (2, 4), (3, 4), (4, 3)</b>. Yours can be different. Check that y gets bigger as you go <b>down</b>: the mouth has bigger y values than the eyes.</p>'
          }],
          finish: [
            'Warm-up: Question 1 is answered.',
            'Part 1: Question 2 explains what changed and why.',
            'Part 2: Question 3 has your prediction, the result and your smiley coordinates, and you opened the check. Question 4 has your Code Coach quiz score.',
            'Part 3: Question 5 has your share link, a screenshot and what happened on the real micro:bit.',
            'Wrap Up: Question 6 names an input, an output and an event.'
          ]
        },
        {
          n: 2, title: 'Loops Inside Loops', key: 'g8-u1-l2', status: 'ready',
          q: 'How can two loops work together to cover a whole grid?',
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
        { n: 4, title: 'Make It Move', key: 'g8-u1-l4', status: 'soon', q: 'How do variables turn a picture into an animation?' },
        { n: 5, title: 'Buttons and Choices', key: 'g8-u1-l5', status: 'soon', q: 'How can a program react to what the user does?' },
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
      n: 2, title: 'Machines That Learn', theme: 'purple', length: '12 meetings',
      question: 'How can a machine learn to recognize something, and who might it get wrong?',
      blurb: 'Train a machine learning model in Code.org’s AI Lab on data your team collects, build it into an app, and find out who it works for and who it gets wrong.',
      project: { key: 'g8-u2-project', title: 'Machine Learning App', status: 'soon',
        text: 'An app built around a model your team trained, tested on people and data it hasn’t seen.' },
      lessons: []
    },
    {
      n: 3, title: 'Apps with Devices', theme: 'teal', length: '16 meetings',
      question: 'How can an app and a device work together?',
      blurb: 'Program apps in Code.org App Lab that use the micro:bit’s buttons, lights and sensors, then design an app and device together for a specific user.',
      project: null,
      lessons: []
    },
    {
      n: 4, title: 'Capstone: Smart School Device', theme: 'orange', length: '24 meetings',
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
