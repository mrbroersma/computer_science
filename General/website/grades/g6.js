// Grade 6. Loaded by index.html after course.js. Edit this file to change Grade 6.
//
// A lesson: { n, title, key, status, q, plan, checks, finish }
//   key     the registry key; the guide button opens SCRIPT_URL?a=<key>
//   status  'ready' (students run it), 'teacher' (teacher runs it) or 'soon' (not built yet)
//   q       the lesson's question
//   plan    [part, ...]: the guide's parts, in order
//   checks  [{ label, when, html }]: answers students open after trying on their own
//   finish  checklist for the end of the lesson
//   extra   optional name of an interactive tool shown on the page (see route-activity.js)

SITE.grades.push({
  n: 6,
  title: 'Grade 6 Computer Science',
  facts: 'Full year · Twice a week · About 72 meetings',
  question: 'How do you give a computer instructions it can follow exactly?',
  intro: [
    'In sixth grade you will learn to think like a programmer: break a big problem into small steps, write instructions a computer can follow exactly, and find and fix your mistakes.',
    'You will write your first programs in Scratch, find out how a computer stores a picture using only 0s and 1s, and finish the year by designing and building your own arcade game.'
  ],
  units: [
    {
      n: 1, title: 'Digital Launch', theme: 'blue', length: '8 meetings',
      question: 'How do I work smart, safe and fair on a computer?',
      blurb: 'Log in, organize your Drive, format documents, keep your accounts safe and credit the work you use.',
      project: { key: 'g6-u1-project', title: 'New Student Survival Guide', status: 'soon',
        text: 'Build a short guide for a student who joins our class in the middle of the year.' },
      lessons: []
    },
    {
      n: 2, title: 'Algorithms and Flowcharts', theme: 'green', length: '12 meetings',
      question: 'How do you give instructions a computer can follow exactly?',
      blurb: 'Write commands for a partner who plays a robot, draw decisions as flowcharts, and test every path.',
      project: { key: 'g6-u2-project', title: 'Help Desk Flowchart', status: 'soon',
        text: 'Pick a common Chromebook problem and draw a troubleshooting flowchart that walks someone to a fix. A classmate tests each path.' },
      lessons: [
        {
          n: 1, title: 'Program Your Partner', key: 'g6-u2-l1', status: 'ready', extra: 'route',
          q: 'How do you write instructions a robot can follow exactly?',
          plan: ['Warm-up: Go to the Door', 'Read This First: Commands and Order', 'Part 1: Write and Test a Route', 'Part 2: Find the Bug', 'Part 3: Turn the Corner', 'Wrap Up'],
          checks: [{
            label: 'Check: Test Your Directions', when: 'after Question 3',
            html: '<p>Command 2, UP, tries to move from B5 onto the blocked square B4. Swap commands 2 and 3.</p><p>The fixed route is <b>RIGHT, RIGHT, UP, RIGHT, RIGHT, UP, UP</b>. It avoids B4 and ends at E2.</p>'
          }],
          finish: [
            'Warm-up: Question 1 has a more precise instruction.',
            'Part 1: Question 2 has your commands, where your partner said the robot stopped, and the website message.',
            'Part 2: Question 3 has both website messages and the two steps you swapped, and you opened the check.',
            'Part 3: Question 4 has your Practice 1 commands and the final website message.',
            'Wrap Up: Question 5 uses a square from the grid.'
          ]
        },
        {
          n: 2, title: 'Draw the Decision', key: 'g6-u2-l2', status: 'ready',
          q: 'How can a diagram show a choice in an algorithm?',
          plan: ['Start: list the steps for choosing a recess activity', 'Build: draw a flowchart that starts with “Is it raining?”', 'Test: trace a rainy day and a dry day on a partner’s flowchart'],
          checks: [{
            label: 'Check: Decision paths', when: 'after you draw your flowchart',
            html: '<p>A yes-or-no decision has <b>two labeled paths</b>, one for Yes and one for No. Each path leads to an activity and an end.</p>'
          }],
          finish: ['My flowchart has a start and an end.', 'Both decisions lead somewhere.', 'I tested both paths.']
        }
      ]
    },
    {
      n: 3, title: 'Coding Stories in Scratch', theme: 'orange', length: '14 meetings',
      question: 'How do events, loops and decisions bring a program to life?',
      blurb: 'Make characters respond to clicks and keys, repeat actions with loops, make choices with if/else and keep track of things with variables.',
      project: { key: 'g6-u3-project', title: 'Interactive Story', status: 'soon',
        text: 'Build a choose-your-path story in Scratch for a younger student, then watch a reader try it.' },
      lessons: []
    },
    {
      n: 4, title: 'Pixels, Color and Binary', theme: 'purple', length: '10 meetings',
      question: 'How does a computer turn 0s and 1s into a picture?',
      blurb: 'Find out how a screen builds a picture from pixels, and how a computer stores each color as a number.',
      project: { key: 'g6-u4-project', title: 'Sprite Studio', status: 'soon',
        text: 'Design a set of pixel sprites with a color key. They become the characters in your Unit 5 game.' },
      lessons: []
    },
    {
      n: 5, title: 'Game Design in MakeCode Arcade', theme: 'red', length: '22 meetings',
      question: 'What makes a game fun, fair and free of bugs?',
      blurb: 'Design and build your own game, write test cases, have classmates playtest it and fix what they find. The year ends with Arcade Day.',
      project: { key: 'g6-u5-project', title: 'Arcade Game', status: 'soon',
        text: 'A game with controls, a score, a way to win or lose, a restart and a credits screen.' },
      lessons: []
    }
  ],
  grading: [
    ['Unit projects', '45%', 'Five projects, each graded with a rubric'],
    ['Activity guides', '30%', 'Your daily activity guide for each lesson'],
    ['Quizzes and checkpoints', '25%', 'Short quizzes about every five lessons, and project milestones such as plans and playtests']
  ],
  needs: ['Your charged Chromebook, every day', 'Your school Google account', 'Your class Scratch account, which your teacher sets up for you', 'A willingness to try things, get them wrong and try again'],
  ai: 'You will not use AI chatbots in sixth grade. You will learn how computers follow instructions exactly and how they store pictures as numbers. That is the starting point for understanding how AI works.'
});
