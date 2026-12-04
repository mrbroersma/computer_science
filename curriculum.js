const guideWebAppUrl = "https://script.google.com/a/macros/dmcsemail.org/s/AKfycbzbFMejt0eoHZ5VyjCDg1ZqWB5XvNC8V7-2oOq8iYImcwRpbBEMeIV5jUn0e_Hb8p0l/exec";

const grades = [
  {
    number: 6,
    title: "Build, test, and explain",
    summary: "Practice typing, write your first programs, and learn how to find and fix bugs.",
    units: [
      {
        id: "typing", title: "Chromebook and Digital Work Skills",
        topics: [
          {
            title: "Open and Reopen Your Guide",
            summary: "Open your own copy, add a test note, and verify it is still there after reopening."
          },
          {
            title: "Take a Typing Baseline",
            summary: "Record speed and accuracy from a short typing sample and choose one improvement goal."
          },
          {
            title: "Practice Home Row",
            summary: "Record two practice results and explain which keys need more work."
          },
          {
            title: "Use Shift and Punctuation",
            summary: "Type a short passage with capitals and punctuation, then correct three errors."
          },
          {
            title: "Use Chromebook Shortcuts",
            summary: "Use copy, paste, undo, and tab switching in a short editing task and describe where each helped. Quiz focus: Guide access, typing routines, and shortcuts.",
            assessment: "Short quiz"
          },
          {
            title: "Check Typing Growth",
            summary: "Repeat the baseline and compare speed and accuracy with your earlier result."
          },
          {
            title: "Name Files Clearly",
            summary: "Rename sample files so their unit, topic, and purpose are easy to identify."
          },
          {
            title: "Organize Your Files",
            summary: "Build a folder structure and show where you saved three files."
          },
          {
            title: "Find a File Again",
            summary: "Use Drive search and folders to retrieve a file, then record the path or search you used."
          },
          {
            title: "Format a Google Doc",
            summary: "Create a readable document with a title, headings, and a short list. Quiz focus: File names, folders, search, and document formatting.",
            assessment: "Short quiz"
          },
          {
            title: "Add an Image and Caption",
            summary: "Insert an image, size it to fit, and add a caption that explains why it belongs."
          },
          {
            title: "Share and Comment in Google Docs",
            summary: "Set the requested sharing access and respond to a specific comment."
          },
          {
            title: "Capture and Label a Screenshot",
            summary: "Capture only the needed area and add a label that explains what it shows."
          },
          {
            title: "Unit Test — Digital Work Skills",
            summary: "Create and format a Doc from a prompt, add a labeled screenshot, then save and retrieve it from the requested folder.",
            assessment: "Unit test"
          }
        ]
      },
      {
        id: "programmer", title: "Algorithms and Flowcharts",
        topics: [
          {
            title: "Program Your Partner",

            question: "How do you write instructions a robot can follow exactly?",
            guideKey: "g6-q2-l1",
            routeActivity: true,
            plan: [
              ["Warm-up and reading · 7 minutes", "Try the opening question and learn the four commands."],
              ["Part 1 · 15 minutes", "Write a route from A5 to E2. Trade roles, follow each other’s instructions, then run your route in Test Your Route and record the result in your own guide."],
              ["Part 2 · 9 minutes", "Run the provided route in Test Your Route, swap two commands, and test again. Record both result messages."],
              ["Part 3 · 5 minutes", "Choose Practice 1 — Turn the corner. Record the commands you entered and the final result message in your guide."],
              ["Wrap up · 4 minutes", "Explain why the order of the commands mattered."]
            ],
            checkName: "Check: Test Your Directions",
            check: "Open this after you answer Question 3. Keep your first answer and add a note if you missed something.",
            answer: "Command 2, UP, tries to move from B5 onto the blocked square B4. Swap commands 2 and 3. The fixed route is RIGHT, RIGHT, UP, RIGHT, RIGHT, UP, UP. It avoids B4 and ends at E2.",
            finish: ["Question 1 has a more precise instruction.", "Question 2 has your commands, your partner’s ending square, and the website’s result message.", "Question 3 has both website messages and explains the swap.", "Question 4 has your Practice 1 commands and the final result message.", "Question 5 explains why the order mattered."],
            standards: ["6-8.DI.1", "6-8.PA.2"]
          },
          {
            title: "Draw the Decision",

            question: "How can a diagram show a choice in an algorithm?",
            guideKey: "g6-q2-l2",
            plan: [
              ["Start", "Make a list of the steps for choosing an indoor or outdoor recess activity."],
              ["Build", "Draw a flowchart. Start with “Is it raining?” Label the two paths Yes and No. Add an activity and an end point on each path."],
              ["Test", "Swap diagrams. Trace one rainy day and one dry day. Mark any place where you get stuck or have two possible next steps."]
            ],
            check: "What should come out of a yes-or-no decision?",
            answer: "Two labeled paths, one for Yes and one for No.",
            finish: ["My flowchart has a start and an end.", "Both decisions lead somewhere.", "I tested both paths."],
            standards: ["6-8.DI.1", "6-8.DI.4"]
          },
          {
            title: "Give Precise Instructions",
            summary: "Write numbered directions for a simple Chromebook task.",
            legacyUnit: "typing"
          },
          {
            title: "Test and Revise Your Directions",
            summary: "Have a partner follow your directions and record one point of confusion and your revision.",
            legacyUnit: "typing"
          },
          {
            title: "Trace an Unfamiliar Flowchart",
            summary: "Follow each branch of a new flowchart and record where it ends. Quiz focus: Sequencing, precise commands, flowchart symbols, and branching.",
            assessment: "Short quiz"
          },
          {
            title: "Debug a Decision Diagram",
            summary: "Find a missing or misleading label, repair the diagram, and show the result of a retest."
          },
          {
            title: "Plan a Two-Decision Flowchart",
            summary: "Build a diagram with two decisions and write test cases that reach different outcomes."
          },
          {
            title: "Unit Test — Algorithms and Flowcharts",
            summary: "Write precise steps for a new scenario, show a Yes/No decision in a flowchart, and trace both paths.",
            assessment: "Unit test"
          }
        ]
      },
      {
        id: "blocks", title: "Block Programming",
        topics: [
          {
            title: "Read a Block Program",
            summary: "Predict what a short stack of blocks will do, run it, and compare the result.",
            legacyUnit: "programmer"
          },
          {
            title: "Make a Character Move",

            question: "How does a program know when to start?",
            plan: [
              ["Start", "Open your class block editor and add a character."],
              ["Build", "Use a start event to move the character to a starting position. Add a key-press event that moves it right. Create a second event that moves it left."],
              ["Test", "Run the program twice. Check that the character resets to the same starting position and that each key moves it in the expected direction."]
            ],
            check: "Which block tells your program when to move?",
            answer: "The key-press event starts the stack. The movement block tells the character what to do next.",
            finish: ["My character has a consistent starting position.", "Two inputs cause different movements.", "I tested both inputs."],
            standards: ["6-8.PA.1", "6-8.PA.2"],
            legacyUnit: "programmer"
          },
          {
            title: "Add a Second Control",
            summary: "Add a second key press and record the starting and ending position for each control.",
            legacyUnit: "programmer"
          },
          {
            title: "Reset and Retest",
            summary: "Make the program reset reliably and record what happens on two fresh runs.",
            legacyUnit: "programmer"
          },
          {
            title: "Use Loops to Repeat",
            summary: "Replace repeated blocks with a loop and compare the two outputs. Quiz focus: Events, controls, reset behavior, and loops.",
            assessment: "Short quiz",
            legacyUnit: "programmer"
          },
          {
            title: "Build a Repeating Pattern",
            summary: "Create a repeated path or drawing and show how changing the repeat count changes it.",
            legacyUnit: "programmer"
          },
          {
            title: "Ask a Yes-or-No Question in Code",
            summary: "Build an if statement and record an input that makes it run and one that does not.",
            legacyUnit: "programmer"
          },
          {
            title: "Choose Between Two Actions",
            summary: "Use if/else and produce a test result for each branch.",
            legacyUnit: "programmer"
          },
          {
            title: "Repeat, Decide, and Debug",

            question: "When should code repeat, and when should it make a decision?",
            plan: [
              ["Plan", "Sketch a small maze with a start, walls, and a goal."],
              ["Build", "Use a repeating loop to check for a wall or goal. Add a condition so the character responds when it touches either one."],
              ["Debug", "Ask a partner to try the maze. Record what you expected, what happened, and one thing you changed. Test again after the change."]
            ],
            check: "Why check for touching the goal inside a loop?",
            answer: "The character can reach the goal after the program starts. A loop lets the program keep checking as the character moves.",
            finish: ["My program uses a loop and a condition.", "I tried reaching the goal and hitting a wall.", "I can explain how I tested a change."],
            standards: ["6-8.PA.1", "6-8.PA.2"],
            legacyUnit: "programmer"
          },
          {
            title: "Debug a Maze Program",
            summary: "Test the wall and goal cases, find the first unexpected behavior, fix one bug, and record the retest. Quiz focus: Conditions, maze behavior, and debugging.",
            assessment: "Short quiz"
          },
          {
            title: "Explain a Program Improvement",
            summary: "Write a reproducible test case and use the result to justify a revision."
          },
          {
            title: "Unit Test — Block Programming",
            summary: "Complete or repair a short program that uses an event, a loop, and a condition. Submit two test results.",
            assessment: "Unit test"
          }
        ]
      },
      {
        id: "games", title: "Game Design and Scoring",
        topics: [
          {
            title: "Plan a Game",
            summary: "Describe the goal, controls, scoring rule, and win condition on one page."
          },
          {
            title: "Make the Player Move",
            summary: "Build player controls and record the result of testing each direction."
          },
          {
            title: "Build a Target or Collectible",
            summary: "Add an object the player can reach and show the starting layout."
          },
          {
            title: "Detect Contact",
            summary: "Use a condition to detect a hit and record a hit and a miss."
          },
          {
            title: "Start and Update a Score",
            summary: "Create a score variable, initialize it to zero, and verify it increases after a valid hit. Quiz focus: Game rules, controls, contact, and score variables.",
            assessment: "Short quiz"
          },
          {
            title: "Prevent Double Scoring",
            summary: "Change the scoring logic so one hit earns one point, then run a hold-contact test."
          },
          {
            title: "Move the Target After a Hit",
            summary: "Reset or relocate the target after scoring and show what happens on consecutive hits."
          },
          {
            title: "Build the Game Loop",
            summary: "Combine player movement, target interaction, and scoring in a playable round."
          },
          {
            title: "Detect a Win",
            summary: "Set a target score and test what happens just below and at that score.",
            legacySlug: "win-and-reset"
          },
          {
            title: "Show the Result to the Player",
            summary: "Add a readable win message or visual cue and check when it appears. Quiz focus: Scoring, game state, win conditions, and feedback.",
            assessment: "Short quiz"
          },
          {
            title: "Reset the Game",
            summary: "Reset score, player position, and target state and record what happens on a second round."
          },
          {
            title: "Plan Tests for the Game",
            summary: "Write cases for movement, score, win, and reset, including one miss or boundary case."
          },
          {
            title: "Test a Partner’s Game",
            summary: "Record a reproducible problem or observation and the steps that led to it."
          },
          {
            title: "Fix a Game Bug",
            summary: "Use the playtest to make one change and show the before-and-after results."
          },
          {
            title: "Write Directions and Credit Assets",
            summary: "Add clear player instructions and credit borrowed images, sounds, or code. Quiz focus: Restart checks, playtesting, and asset credit.",
            assessment: "Short quiz",
            legacySlug: "test-and-credit-your-game"
          },
          {
            title: "Unit Test — Game Design and Scoring",
            summary: "Demonstrate movement, one-point scoring, a win, and a clean restart. Submit a test record and explain one fix.",
            assessment: "Unit test"
          }
        ]
      },
      {
        id: "pixels", title: "Pixels, Color, and Binary",
        topics: [
          {
            title: "Meet the Pixel",
            summary: "Compare images at different sizes and explain why individual squares become visible.",
            legacyUnit: "devices"
          },
          {
            title: "Read Binary Pixels",
            summary: "Decode a small black-and-white image from a grid of 0s and 1s.",
            legacyUnit: "devices",
            legacySlug: "binary-pixels"
          },
          {
            title: "Encode Your Own Pixel Image",
            summary: "Design a black-and-white icon and give a partner the encoding to reconstruct it.",
            legacyUnit: "devices"
          },
          {
            title: "Compare Image Resolution",
            summary: "Draw or compare two grids of the same image and explain what detail changed.",
            legacyUnit: "devices"
          },
          {
            title: "Mix RGB Colors",
            summary: "Change one color channel at a time and record the values and resulting colors. Quiz focus: Pixels, binary encoding, resolution, and RGB channels.",
            assessment: "Short quiz",
            legacyUnit: "devices"
          },
          {
            title: "Read Hexadecimal Color Codes",
            summary: "Match hex color codes to RGB examples and verify your predictions with a color tool.",
            legacyUnit: "devices"
          },
          {
            title: "Build a Small Color Palette",
            summary: "Create a limited set of colors and record the RGB or hex values for each.",
            legacyUnit: "devices"
          },
          {
            title: "Make a Digital Pixel Design",
            summary: "Create a pixel image with your palette and provide a key someone else could use.",
            legacyUnit: "devices"
          },
          {
            title: "Explain How a Computer Stores Your Image",
            summary: "Use your pixel grid and color key to explain how the image can be reconstructed.",
            legacyUnit: "devices"
          },
          {
            title: "Unit Test — Pixels, Color, and Binary",
            summary: "Decode a black-and-white image, encode a small design, and explain how an RGB or hex color value is used.",
            assessment: "Unit test"
          }
        ]
      },
      {
        id: "devices", title: "Devices, Troubleshooting, and Design",
        topics: [
          {
            title: "Identify Inputs, Outputs, and Storage",
            summary: "Label example devices and explain what information goes in, out, or stays stored."
          },
          {
            title: "Check Before You Click",
            summary: "Review sample sign-in and sharing prompts and explain which actions you would take.",
            legacyUnit: "typing"
          },
          {
            title: "Describe a Device Problem Clearly",
            summary: "Turn a vague report into a useful description of the symptom and conditions."
          },
          {
            title: "Troubleshoot One Change at a Time",
            summary: "Test likely causes in a practice scenario and record what each test showed.",
            legacySlug: "troubleshoot-a-device"
          },
          {
            title: "Write Troubleshooting Directions",
            summary: "Create a short decision tree for a familiar classroom device issue. Quiz focus: Device roles, safe choices, symptoms, and troubleshooting steps.",
            assessment: "Short quiz"
          },
          {
            title: "Check Readability and Contrast",
            summary: "Compare two screen designs and explain which elements are easier to read."
          },
          {
            title: "Design for the User",
            summary: "Revise a screen or instruction sheet using a specific usability observation."
          },
          {
            title: "Test Your Redesign",
            summary: "Have someone try the revised version and record where they succeeded or got stuck."
          },
          {
            title: "Assemble a Digital Work Sample",
            summary: "Use a checklist to organize, label, and review a small set of class files.",
            legacyUnit: "typing"
          },
          {
            title: "Choose Work for a Portfolio",
            summary: "Select examples from the year and annotate the skills each one shows. Quiz focus: Decision trees, readability, usability, and revision.",
            assessment: "Short quiz"
          },
          {
            title: "Share a Year-End Portfolio",
            summary: "Present a work sample and explain how testing, feedback, or practice improved it."
          },
          {
            title: "Unit Test — Troubleshooting and Design",
            summary: "Work through a device problem, record your tests, and revise a short set of directions using a readability or usability criterion.",
            assessment: "Unit test"
          }
        ]
      }
    ]
  },
  {
    number: 7,
    title: "Investigate and design",
    summary: "Work with real data, see how messages travel, and design tools for other people.",
    units: [
      { id: "data", title: "Data Detectives", topics: ["Ask a Useful Question", "Plan and Collect Data", "Collect and Clean Data", "Summarize the Results", "Make a Chart and Defend a Claim", "Present a Data Story"] },
      { id: "networks", title: "How a Message Gets There", topics: ["Map a Network", "Packets and Protocols", "Trace a Website Request", "Protect a Device and an Account", "Model a Private Message", "Diagnose a Message Problem"] },
      { id: "design", title: "Design for More People", topics: ["Identify Users and Tasks", "Audit an Interface", "Compare Human and Machine Input", "Sketch a Redesign", "Redesign One Interaction", "Explain the Design Change"] },
      { id: "tools", title: "Build a Tool for Someone Else", topics: ["Define the User’s Need", "Plan with Pseudocode", "Make a Reusable Function", "Build the Tool", "Test with Your Audience", "Document and Credit Your Work"] }
    ]
  },
  {
    number: 8,
    title: "Build a system",
    summary: "Write more capable programs, work with devices and data, and build a project for a school audience.",
    units: [
      { id: "studio", title: "Programming Studio", topics: ["Nested loops", "Compound conditions and expressions", "Functions with parameters", "Test and document a program"] },
      { id: "hardware", title: "Physical Computing and Data", topics: ["Read a sensor", "Exchange readings between devices", "Clean and interpret data", "Troubleshoot the system"] },
      { id: "choices", title: "Technology Choices", topics: ["Compare human and machine interpretation", "Investigate bias and accessibility", "Weigh privacy and security tradeoffs"] },
      { id: "capstone", title: "Capstone for a School Audience", topics: ["Gather user input", "Plan and prototype", "Test with users", "Revise and document"] },
      { id: "showcase", title: "Showcase and Catch-Up", topics: ["Demonstrate your project", "Reflect on your changes"] }
    ]
  }
];
