// Grade 6. Loaded by index.html after course.js. Edit this file to change Grade 6.
//
// A lesson: { n, title, key, status, q, review, plan, checks, finish, resources, extra }
//   key     the registry key; the guide button opens SCRIPT_URL?a=<key>
//   status  'ready' (students run it), 'teacher' (teacher runs it) or 'soon' (not built yet)
//   q       the lesson's question
//   plan    [part, ...]: the guide's parts, in order
//   checks  [{ label, when, html }]: answers students open after trying on their own
//   finish  checklist for the end of the lesson
//   resources [{ title, url, text }]: outside websites the guide sends students to
//   review  { big, text: [paragraph, ...], words: [[word, meaning, example], ...] }: the study guide
//           at the bottom of the lesson page and on the unit page. Use the guide's Quick Review and Key Words.
//   extra   optional name of an interactive tool shown on the page (see route-activity.js)
//
// A unit can have slides: the share link to its Google Slides deck (made in General/slides). Set the deck to
// "Anyone at DeMotte Christian with the link can view" so students can open it from the unit page.
// A unit can list quizzes: [{ key, title, text }]. Each shows on the unit page with a Start button while its
// registry row is Open. The quiz itself is a Google Form built from the registry's Quiz Bank tab.

SITE.grades.push({
  n: 6,
  title: 'Grade 6 Computer Science',
  question: 'How do you give a computer instructions it can follow exactly?',
  intro: [
    'In sixth grade you will learn to think like a programmer: break a big problem into small steps, write instructions a computer can follow exactly, and find and fix your mistakes.',
    'You will write your first programs in Scratch, find out how a computer stores a picture using only 0s and 1s, and finish the year by designing and building your own arcade game.'
  ],
  units: [
    {
      n: 1, title: 'Digital Launch', theme: 'blue',
      question: 'How do I work smart, safe and fair on a computer?',
      blurb: 'Log in, organize your Drive, format documents, keep your accounts safe and credit the work you use.',
      project: { key: 'g6-u1-project', title: 'New Student Survival Guide', status: 'soon',
        text: 'Build a short guide for a student who joins our class in the middle of the year.' },
      lessons: []
    },
    {
      n: 2, title: 'Algorithms and Flowcharts', theme: 'green',
      slides: 'https://docs.google.com/presentation/d/1c3PanLol5Xm4mqmHqbnoFLKXsj6-TRTz8r9DdbUcbk4/edit?usp=sharing',
      question: 'How do you give instructions a computer can follow exactly?',
      blurb: 'Write commands for a partner who plays a robot, draw decisions as flowcharts, and test every path.',
      project: { key: 'g6-u2-project', title: 'Help Desk Flowchart', status: 'ready',
        text: 'Three class meetings. Pick a common Chromebook problem and draw a troubleshooting flowchart that walks a stuck classmate to a fix. Day 1: plan and draw. Day 2: a classmate tests every path, and you fix what didn’t work. Day 3: showcase.' },
      lessons: [
        {
          n: 1, title: 'Program Your Partner', key: 'g6-u2-l1', status: 'ready', extra: 'route',
          resources: [{ title: 'Blockly Games: Maze', url: 'https://blockly.games/maze', text: 'Done Early: snap blocks together to move through a maze. Try levels 1 to 3.' }],
          q: 'How do you write instructions a robot can follow exactly?',
          review: {
            big: "A computer does exactly what you say, in the order you say it.",
            text: [
              "A computer, or a robot, can’t guess what you mean. You wrote an <b>algorithm</b>, a list of <b>commands</b> like RIGHT and UP, to move a robot across a grid without hitting the blocked squares. Each command is one exact step, and the <b>sequence</b> matters: the same commands in a different order can send the robot somewhere else.",
              "When a route didn’t work, you <b>debugged</b> it: you found the command that caused the problem, fixed it and tested the route again. Programmers do this all the time. A <b>bug</b> isn’t a failure. It’s just the next thing to fix."
            ],
            words: [
              ["algorithm", "A set of steps for doing a task.", "A recipe, or a route for the robot"],
              ["command", "One instruction the robot can follow.", "RIGHT moves the robot one square to the right"],
              ["sequence", "The order of the steps.", "RIGHT then UP can take a different path from UP then RIGHT"],
              ["bug", "A mistake that causes an unexpected result.", "A command that sends the robot into a blocked square"],
              ["debugging", "Finding the cause of a bug, fixing it and testing again.", "Swapping two commands, then running the route again"]
            ]
          },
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
          review: {
            big: "A flowchart shows every path an algorithm can take.",
            text: [
              "You drew a <b>flowchart</b>, a diagram that shows the steps of an algorithm with shapes and arrows. Ovals mark Start and End, rectangles are steps, and a diamond is a <b>decision</b>: a yes-or-no question like “Is it raining?”",
              "A decision splits the path into two <b>branches</b>, one labeled Yes and one labeled No. The question it checks is a <b>condition</b>, and it is either true or false. You <b>traced</b> both paths to make sure every one reaches End."
            ],
            words: [
              ["flowchart", "A diagram that uses shapes and arrows to show the steps of an algorithm.", "A diagram for choosing a recess activity"],
              ["decision", "A yes-or-no question that decides what happens next. Drawn as a diamond.", "“Is it raining?”"],
              ["branch", "A path that leaves a decision. Each one is labeled Yes or No.", "The Yes arrow leads to “Play board games”"],
              ["condition", "The thing a decision checks. It is either true or false.", "“It is raining” is true or false today"],
              ["trace", "Follow the arrows one step at a time to see where a path leads.", "Start → Is it raining? → No → Play soccer → End"]
            ]
          },
          plan: ['Warm-up: Rainy Day, Dry Day', 'Read This First: Shapes With Jobs', 'Part 1: Draw the Recess Decision', 'Part 2: Test Both Paths', 'Wrap Up'],
          checks: [{
            label: 'Check: Decision Paths', when: 'after Question 3',
            html: '<p>A working recess flowchart has:</p><ul><li>An oval <b>Start</b> at the top and an oval <b>End</b> at the bottom.</li><li>A diamond with the question <b>Is it raining?</b></li><li><b>Two arrows</b> leaving the diamond, one labeled <b>Yes</b> and one labeled <b>No</b>.</li><li>A rectangle activity on each path, and an arrow from each activity to End.</li></ul><p>Trace it: Start → Is it raining? → <b>Yes</b> → your rainy-day activity → End. Then Start → Is it raining? → <b>No</b> → your dry-day activity → End. If either trace gets stuck or has to guess which way to go, something is missing.</p>'
          }],
          finish: [
            'Warm-up: Question 1 has a rainy-day and a dry-day activity.',
            'Part 1: Question 2 has your flowchart with Start, End, a diamond and two labeled paths.',
            'Part 2: Question 3 shows where each test ended up and what you changed, and you opened the check.',
            'Wrap Up: Question 4 uses one path from your flowchart.'
          ]
        },
        {
          n: 3, title: 'Break It Down', key: 'g6-u2-l3', status: 'ready',
          resources: [{ title: 'Google Slides', url: 'https://slides.google.com', text: 'Part 3: your partner follows your steps to make the welcome sign.' }],
          q: 'How do you solve a problem that’s too big to solve at once?',
          review: {
            big: "Big problems are small problems stacked together.",
            text: [
              "You <b>decomposed</b> a big job, planning a game afternoon, into smaller <b>subtasks</b>. Each subtask is small enough to plan, do and check on its own, and each one is made of <b>steps</b>.",
              "Some subtasks have to happen in a certain <b>order</b>, and others can happen in any order. Programmers decompose every big program, so when something breaks, they only have to fix one small part."
            ],
            words: [
              ["decompose", "Break a big problem into smaller parts.", "Splitting “clean my room” into bed, floor, desk and closet"],
              ["subtask", "One of the smaller parts of a big task.", "“Make the bed”"],
              ["step", "One action inside a subtask.", "“Pull the blanket up to the pillow”"],
              ["order", "Which subtasks must come before others.", "You buy the supplies before you decorate"]
            ]
          },
          plan: ['Warm-up: A Big Job', 'Read This First: One Piece at a Time', 'Part 1: Break Down the Game Afternoon', 'Part 2: Put It in Order', 'Part 3: Precise Steps', 'Wrap Up'],
          checks: [{
            label: 'Check: Order Matters', when: 'after Questions 3 and 4',
            html: '<p>Your list can be different. Here is one plan that works:</p><table><tr><th>Order</th><th>Subtask</th><th>Has to happen after…</th></tr><tr><td>1</td><td>Pick a date and get permission</td><td>Nothing. It comes first.</td></tr><tr><td>2</td><td>Choose the games</td><td>1</td></tr><tr><td>3</td><td>Make a list of supplies</td><td>2</td></tr><tr><td>4</td><td>Gather the supplies</td><td>3</td></tr><tr><td>5</td><td>Make a welcome sign</td><td>1 (any time before the event)</td></tr><tr><td>6</td><td>Set up the gym</td><td>4</td></tr><tr><td>7</td><td>Run the games</td><td>6</td></tr><tr><td>8</td><td>Clean up</td><td>7</td></tr></table><p><b>Order matters</b> when one subtask needs something another one makes: you can’t gather supplies until you know which games you’re playing. <b>Order doesn’t matter</b> when two subtasks don’t depend on each other: the welcome sign can be made before or after the supplies are gathered.</p>'
          }],
          finish: [
            'Warm-up: Question 1 names a big job and its smaller jobs.',
            'Part 1: Question 2 lists at least 6 subtasks.',
            'Part 2: Question 3 puts them in order, Question 4 explains when order matters, and you opened the check.',
            'Part 3: Question 5 has your sign steps, and Question 6 explains one fix.',
            'Wrap Up: Question 7 uses the game afternoon.'
          ]
        },
        {
          n: 4, title: 'Say It Again', key: 'g6-u2-l4', status: 'ready', extra: 'loops',
          resources: [{ title: 'Blockly Games: Maze', url: 'https://blockly.games/maze', text: 'Part 3: solve levels 1 to 5 using repeat until.' }],
          q: 'How can a short set of instructions do a lot of work?',
          review: {
            big: "When steps repeat, use a loop.",
            text: [
              "You learned to spot a <b>pattern</b>, a group of steps that shows up again and again, and replace it with a <b>loop</b>. REPEAT 4 RIGHT does the same thing as RIGHT RIGHT RIGHT RIGHT, and REPEAT 3 [RIGHT UP] repeats the whole group in the brackets.",
              "Loops make an algorithm shorter and more <b>efficient</b> to write. If the repeating part has a bug, you fix it in one place. You used loops in the route tester and in Blockly Games Maze."
            ],
            words: [
              ["loop", "Instructions that repeat a set of steps.", "REPEAT 4 RIGHT"],
              ["repeat", "Do the same steps again. The number says how many times.", "REPEAT 3 [RIGHT UP] moves right, up three times"],
              ["pattern", "A group of steps that shows up again and again.", "In RIGHT UP RIGHT UP RIGHT UP, the pattern is RIGHT UP"],
              ["efficient", "Doing the job with less work or fewer instructions.", "A 1-line loop instead of 8 commands"]
            ]
          },
          plan: ['Warm-up: Twenty Jumping Jacks', 'Read This First: Loops', 'Part 1: Spot the Pattern', 'Part 2: Loop the Staircase', 'Part 3: Loops in a Real Game', 'Wrap Up'],
          checks: [{
            label: 'Check: Spot the Pattern', when: 'after Question 2',
            html: '<table><tr><th>Route</th><th>Pattern</th><th>Loop</th></tr><tr><td>A</td><td>DOWN</td><td><b>REPEAT 3 DOWN</b></td></tr><tr><td>B</td><td>UP RIGHT</td><td><b>REPEAT 4 [UP RIGHT]</b></td></tr><tr><td>C</td><td>RIGHT RIGHT DOWN</td><td><b>REPEAT 3 [RIGHT RIGHT DOWN]</b></td></tr><tr><td>D</td><td>LEFT UP UP</td><td><b>REPEAT 2 [LEFT UP UP]</b></td></tr></table><p>To check a loop, count the moves: the number of moves in the pattern times the repeat number should equal the number of moves in the long route. Route C has 3 moves in the pattern, repeated 3 times: 9 moves.</p>'
          }],
          finish: [
            'Warm-up: Question 1 is answered.',
            'Part 1: Question 2 has a pattern and a loop for all four routes, and you opened the check.',
            'Part 2: Question 3 has both versions of the Staircase route and the website message.',
            'Part 3: Question 4 has your highest Blockly Maze level and a screenshot of your level 5 blocks.',
            'Wrap Up: Question 5 compares fixing a loop with fixing the long version.'
          ]
        },
        {
          n: 5, title: 'Plan Like a Programmer', key: 'g6-u2-l5', status: 'ready',
          resources: [{ title: 'Blockly Games: Maze', url: 'https://blockly.games/maze', text: 'Part 3: levels 6 to 9 add if and if-else decisions. Level 10 is the challenge.' }],
          q: 'How do programmers plan before they code?',
          review: {
            big: "Pseudocode is a plan for a program, written in plain words.",
            text: [
              "You wrote <b>pseudocode</b>: a plan for a program in plain words and a few keywords. It isn’t a real programming language, so anyone can read it, but it can show everything you’ve learned so far: steps in a sequence, loops (REPEAT) and decisions (IF … ELSE).",
              "An algorithm takes an <b>input</b>, like a person’s age, and gives an <b>output</b>, like a ticket price. To <b>trace</b> pseudocode, pick an input and follow it one line at a time to see what comes out."
            ],
            words: [
              ["pseudocode", "A plan for a program written in plain words and a few keywords.", "IF it is raining THEN take an umbrella"],
              ["input", "Information that goes into an algorithm.", "A person’s age"],
              ["output", "What an algorithm gives back or shows.", "“Ticket: $3”"],
              ["trace", "Follow an algorithm one line at a time with a sample input.", "Age 8 → under 12? Yes → “Ticket: $3”"]
            ]
          },
          plan: ['Warm-up: What Goes In, What Comes Out', 'Read This First: Pseudocode', 'Part 1: Trace the Ticket Booth', 'Part 2: Pack the Backpack', 'Part 3: Decisions in a Real Game', 'Wrap Up'],
          checks: [{
            label: 'Check: Ticket Booth', when: 'after Question 2',
            html: '<table><tr><th>Age</th><th>Under 12?</th><th>Output</th></tr><tr><td>8</td><td>Yes</td><td>Ticket: $3</td></tr><tr><td>12</td><td><b>No</b></td><td><b>Ticket: $5</b></td></tr><tr><td>30</td><td>No</td><td>Ticket: $5</td></tr></table><p>Age 12 is the tricky one. 12 is not <i>under</i> 12, so the ELSE path runs. A computer follows the words exactly. If the theater wanted 12-year-olds to pay $3, the pseudocode would need to say “12 or under.” Inputs right at the edge are great test cases.</p>'
          }, {
            label: 'Check: Backpack Pseudocode', when: 'after Question 3',
            html: '<p>Yours can use different words. It should have the same parts in the same order:</p><pre style="background:#f5f6f8;padding:12px;border-radius:8px;white-space:pre-wrap">check the planner\nREPEAT 3 TIMES\n    put the next homework folder in the bag\nEND REPEAT\nIF it is a gym day THEN\n    pack the gym shoes\nELSE\n    skip the gym shoes\nEND IF\nzip the bag</pre><p>The loop is the folders (3 times). The decision is “Is it a gym day?” Zipping the bag is outside both, so it happens once, at the end.</p>'
          }],
          finish: [
            'Warm-up: Question 1 names an input, an output and a decision.',
            'Part 1: Question 2 has all three outputs, checked.',
            'Part 2: Question 3 has backpack pseudocode with a REPEAT and an IF … ELSE, checked.',
            'Part 3: Question 4 has your highest Blockly Maze level, a screenshot and the same solution as pseudocode. Question 5 explains what your partner found.',
            'Wrap Up: Question 6 uses something from today.'
          ]
        },
        {
          n: 6, title: 'More Than One Choice', key: 'g6-u2-l6', status: 'ready',
          q: 'What happens when an algorithm has to make several decisions?',
          review: {
            big: "Every decision needs a path for each answer, and every ending needs a test.",
            text: [
              "Your flowcharts had more than one decision. When the answer to one decision is No, the arrow can lead to the next decision instead of an ending, so each answer sends you down its own <b>path</b> to an <b>ending</b>. Every diamond needs two labeled arrows, Yes and No, or the algorithm gets stuck with nowhere to go.",
              "The order of the decisions matters: the first Yes wins, so a question further down may never get asked. That’s how the alarm clock missed early practice on a late-start day. To be sure a flowchart works, write a <b>test case</b> for every ending: a made-up situation and the <b>outcome</b> you expect."
            ],
            words: [
              ["path", "The route from Start to one ending, following one answer at each decision.", "Start → School day? Yes → Late start? Yes → 7:30 alarm"],
              ["ending", "An oval where a path stops. A flowchart can have several.", "End: Sleep in"],
              ["outcome", "What happens at the end of a path.", "The alarm is set for 6:00"],
              ["test case", "A made-up situation you run through an algorithm, with the ending you expect.", "“It’s Saturday.” Expected: Sleep in"]
            ]
          },
          plan: ['Warm-up: Questions in a Row', 'Read This First: Decisions in a Row', 'Part 1: Trace the Alarm Clock', 'Part 2: Draw Your Own', 'Part 3: Test Every Ending', 'Wrap Up'],
          checks: [{
            label: 'Check: Alarm Clock', when: 'after Questions 2 and 3',
            html: '<table><tr><th>Test case</th><th>Path</th><th>Ending</th></tr><tr><td>A normal Tuesday, no practice</td><td>A: Yes, B: No, C: No</td><td>End 4: Alarm at 6:45</td></tr><tr><td>Wednesday, late start, no practice</td><td>A: Yes, B: Yes</td><td>End 2: Alarm at 7:30</td></tr><tr><td>Monday, early practice</td><td>A: Yes, B: No, C: Yes</td><td>End 3: Alarm at 6:00</td></tr><tr><td>Thursday, late start <b>and</b> early practice</td><td>A: Yes, B: <b>Yes</b></td><td><b>End 2: Alarm at 7:30</b></td></tr></table><p><b>Question 3:</b> Thursday is a bug. The flowchart asks about late start first, and the first Yes wins, so it never asks about practice and the student oversleeps. One fix: ask <b>Do I have early practice?</b> before <b>Is it a late-start day?</b> Another: add a practice question on the late-start path too. Either works if every test case now gives the right time.</p>'
          }, {
            label: 'Check: Every Ending', when: 'after Question 5',
            html: '<p>Everyone’s flowchart is different, so check yours against this list:</p><ul><li>At least <b>two diamonds</b> and at least <b>three ending ovals</b>.</li><li>Every diamond has <b>two arrows</b>, labeled <b>Yes</b> and <b>No</b>.</li><li>Count your endings, then count your test cases. They should be <b>the same number</b>, one test for every ending.</li><li>Every test has an expected ending and where your partner actually ended. If any test didn’t match, you fixed the drawing and tested that ending again.</li></ul><p>Example for a coat flowchart with four endings: “It’s raining” → raincoat. “It’s 30°F and dry” → winter coat. “It’s 50°F and dry” → hoodie. “It’s 75°F and dry” → no coat.</p>'
          }],
          finish: [
            'Warm-up: Question 1 lists your questions in order.',
            'Part 1: Question 2 has the path and ending for all four test cases. Question 3 explains the Thursday problem and a fix, and you opened the check.',
            'Part 2: Question 4 has your flowchart with at least two decisions, three endings and every arrow labeled.',
            'Part 3: Question 5 has a test case for every ending, traced by your partner, and you opened the check.',
            'Wrap Up: Question 6 uses your own flowchart.'
          ]
        }
      ]
    },
    {
      n: 3, title: 'Coding Stories in Scratch', theme: 'orange',
      question: 'How do events, loops and decisions bring a program to life?',
      blurb: 'Make characters respond to clicks and keys, repeat actions with loops, make choices with if/else and keep track of things with variables.',
      project: { key: 'g6-u3-project', title: 'Interactive Story', status: 'soon',
        text: 'Build a choose-your-path story in Scratch for a younger student, then watch a reader try it.' },
      lessons: []
    },
    {
      n: 4, title: 'Pixels, Color and Binary', theme: 'purple',
      question: 'How does a computer turn 0s and 1s into a picture?',
      blurb: 'Find out how a screen builds a picture from pixels, and how a computer stores each color as a number.',
      project: { key: 'g6-u4-project', title: 'Sprite Studio', status: 'soon',
        text: 'Design a set of pixel sprites with a color key. They become the characters in your Unit 5 game.' },
      lessons: []
    },
    {
      n: 5, title: 'Game Design in MakeCode Arcade', theme: 'red',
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
