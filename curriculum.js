const guideWebAppUrl = "https://script.google.com/a/macros/dmcsemail.org/s/AKfycbzbFMejt0eoHZ5VyjCDg1ZqWB5XvNC8V7-2oOq8iYImcwRpbBEMeIV5jUn0e_Hb8p0l/exec";

const grades = [
  {
    number: 6,
    title: "Build, test, and explain",
    summary: "Practice typing, write your first programs, and learn how to find and fix bugs.",
    units: [
      { id: "typing", period: "Quarter 1", title: "Typing and Chromebook Routines", topics: ["Typing accuracy and growth", "Organize your files", "Give precise instructions"] },
      {
        id: "programmer", period: "Quarter 2", title: "Think Like a Programmer",
        summary: "Turn an idea into steps, build it with code, and improve it after someone tries it. Six lessons span 16 class meetings, with two flex meetings at the end of the quarter.",
        flexTime: "Meetings 17–18 are for catch-up, reteaching, or finishing the programming project.",
        topics: [
          {
            title: "Program Your Partner",
            meetingRange: "Meetings 1–2",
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
            meetingRange: "Meetings 3–4",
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
            title: "Make a Character Move",
            meetingRange: "Meetings 5–7",
            question: "How does a program know when to start?",
            plan: [
              ["Start", "Open your class block editor and add a character."],
              ["Build", "Use a start event to move the character to a starting position. Add a key-press event that moves it right. Create a second event that moves it left."],
              ["Test", "Run the program twice. Check that the character resets to the same starting position and that each key moves it in the expected direction."]
            ],
            check: "Which block tells your program when to move?",
            answer: "The key-press event starts the stack. The movement block tells the character what to do next.",
            finish: ["My character has a consistent starting position.", "Two inputs cause different movements.", "I tested both inputs."],
            standards: ["6-8.PA.1", "6-8.PA.2"]
          },
          {
            title: "Use Loops to Repeat",
            meetingRange: "Meetings 8–9",
            question: "How can a loop replace repeated instructions?"
          },
          {
            title: "Repeat, Decide, and Debug",
            meetingRange: "Meetings 10–13",
            question: "When should code repeat, and when should it make a decision?",
            plan: [
              ["Plan", "Sketch a small maze with a start, walls, and a goal."],
              ["Build", "Use a repeating loop to check for a wall or goal. Add a condition so the character responds when it touches either one."],
              ["Debug", "Ask a partner to try the maze. Record what you expected, what happened, and one thing you changed. Test again after the change."]
            ],
            check: "Why check for touching the goal inside a loop?",
            answer: "The character can reach the goal after the program starts. A loop lets the program keep checking as the character moves.",
            finish: ["My program uses a loop and a condition.", "I tried reaching the goal and hitting a wall.", "I can explain how I tested a change."],
            standards: ["6-8.PA.1", "6-8.PA.2"]
          },
          {
            title: "Explain and Improve a Program",
            meetingRange: "Meetings 14–16",
            question: "How can a test case help you find and explain a bug?"
          }
        ]
      },
      { id: "games", period: "Quarter 3", title: "Make a Game That Keeps Score", topics: ["Store a score", "Win and reset", "Test and credit your game"] },
      { id: "devices", period: "Quarter 4", title: "Color, Code, and Devices", topics: ["Binary pixels", "RGB and hexadecimal color", "Troubleshoot a device", "Design for the user"] }
    ]
  },
  {
    number: 7,
    title: "Investigate and design",
    summary: "Work with real data, see how messages travel, and design tools for other people.",
    units: [
      { id: "data", period: "Quarter 1", title: "Data Detectives", topics: ["Ask a useful question", "Collect and clean data", "Make a chart and defend a claim"] },
      { id: "networks", period: "Quarter 2", title: "How a Message Gets There", topics: ["Packets and protocols", "Protect a device and an account", "Model a private message"] },
      { id: "design", period: "Quarter 3", title: "Design for More People", topics: ["Audit an interface", "Compare human and machine input", "Redesign one interaction"] },
      { id: "tools", period: "Quarter 4", title: "Build a Tool for Someone Else", topics: ["Plan with pseudocode", "Make a reusable function", "Test with your audience", "Document and credit your work"] }
    ]
  },
  {
    number: 8,
    title: "Build a system",
    summary: "Write more capable programs, work with devices and data, and build a project for a school audience.",
    units: [
      { id: "studio", period: "Weeks 1–4", title: "Programming Studio", topics: ["Nested loops", "Compound conditions and expressions", "Functions with parameters", "Test and document a program"] },
      { id: "hardware", period: "Weeks 5–8", title: "Physical Computing and Data", topics: ["Read a sensor", "Exchange readings between devices", "Clean and interpret data", "Troubleshoot the system"] },
      { id: "choices", period: "Weeks 9–11", title: "Technology Choices", topics: ["Compare human and machine interpretation", "Investigate bias and accessibility", "Weigh privacy and security tradeoffs"] },
      { id: "capstone", period: "Weeks 12–17", title: "Capstone for a School Audience", topics: ["Gather user input", "Plan and prototype", "Test with users", "Revise and document"] },
      { id: "showcase", period: "Week 18", title: "Showcase and Catch-Up", topics: ["Demonstrate your project", "Reflect on your changes"] }
    ]
  }
];
