// Grade 8. Loaded by index.html after course.js. Edit this file to change Grade 8.
// Lesson fields are described at the top of grades/g6.js.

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
        { n: 1, title: 'Hello, micro:bit', key: 'g8-u1-l1', status: 'soon', q: 'How does a micro:bit know which light to turn on?' },
        { n: 2, title: 'Loops Inside Loops', key: 'g8-u1-l2', status: 'soon', q: 'How can two loops work together to cover a whole grid?' },
        { n: 3, title: 'Two Conditions at Once', key: 'g8-u1-l3', status: 'soon', q: 'How can a program check more than one thing before it acts?' },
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
