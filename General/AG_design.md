# Activity guide format (Grades 6–8)

Every middle school activity guide copies the CFDA guide format. The model is CFDA's **Unit 1 Lesson 1: Rules or Learning?** (`CFDA/Example Activity Guides/`), with **Unit 4 Lesson 1: Why Cybersecurity Matters** as a second example. `General/guide_template.html` contains every piece below, ready to copy. Upload it to Drive as a Google Doc (see **Building a guide**).

One change from CFDA: **no times.** Part banners don't say "about N minutes," and no partner keeps time. Class periods differ between grades, and the website no longer shows times either.

## Order of a guide

1. **Name line.** `Name: ______ Period: ______ Date: ______` (11 pt, #222222).
2. **Title** (Heading 1, 24 pt bold, the unit's main color): `<Lesson title> — Activity Guide`.
3. **Subtitle** (11 pt, #4A4F5E): `Grade 6 · Unit 2: Algorithms and Flowcharts · Lesson 1 · <essential question>`.
4. **AI tag legend** (9 pt, #4A4F5E), Grade 8 only (see **AI tags**).
5. **HOW THIS WORKS** callout. Partners or self-run, what to keep open (the lesson page on cs.dmcsemail.org), "Partner A reads each step out loud. Switch readers at the start of each Part. Each of you types your own answers in your own copy of this guide." "Your teacher can see this guide while you work. It saves by itself, so there is nothing to turn in." "Stuck? 1) Reread the step. 2) Ask your partner. 3) Check the lesson page. 4) Raise your hand."
6. **📌 QUICK REVIEW — study this page for the quiz** callout. One-line big idea (12 pt bold, unit color), then "What to know:" with 3–5 bullets that sum up the lesson.
7. **📖 KEY WORDS — study these for the quiz.** Three-column table: Word | What it means | Example.
8. **Warm-up** banner. A short question about something familiar, answered in a response box or small table. Often revisited at the end.
9. **Read This First** banner. A short reading that teaches the idea, with a table or example where it helps, ending in a **THE BIG IDEA** callout.
10. **Part 1, Part 2, …** banners. Each Part: directions, the tables or diagrams students need, numbered questions with response boxes, and a **CHECK YOURSELF** or **✅ CHECK YOUR ANSWER** callout.
11. **Wrap Up** banner. One numbered question that asks students to explain with evidence from their own work.
12. **BEFORE YOU FINISH** callout. A ☐ checklist naming each Part's tables and question numbers.
13. **DONE EARLY?** callout. An optional challenge on the same skill, with a response box.

Number questions straight through the guide (1, 2, 3 …), not per Part, so the checklist and the grading can name them.

## Pieces and their styles

All text is Arial. Body text is 11 pt, #222222. The Doc is **pageless**, like CFDA's guides (0.5 in margins underneath, for printing). Every box is a one-cell table so it grows as students type.

| Piece | Look |
| --- | --- |
| **Part banner** | One-cell table filled with the unit's main color. White bold 13 pt: `Part 1 — <Name>`. No time. Blank paragraph after. |
| **Response box** | One-cell table. Fill: unit's box tint. Border 1 pt, unit's line color. Starts with a sentence starter in #8A8F99 italic (`It is hard because…`), then 2–3 empty lines. Directly below its numbered question. |
| **Question** | Numbered, 11 pt, #222222: `3. What pattern did you find?` In Grade 8, an AI tag on the line above it. |
| **Data table** | Header row #1F2A44 with white bold text. Body rows white, borders 0.5 pt #C9CDD6. Empty cells are where students type. |
| **Key words table** | Same, 10 pt, rows alternating the unit's light color and white. |
| **Callout** | One-cell table with a 4 pt left bar and a pale fill. Label in bold 9 pt capitals in the bar's color, text 11 pt. Kinds below. |

| Callout | Fill | Left bar and label |
| --- | --- | --- |
| HOW THIS WORKS | unit light | unit main |
| THE BIG IDEA | unit light | unit main; text 14 pt bold in the unit's deep color |
| 📌 QUICK REVIEW, DONE EARLY? | #EEF1F6 | #1F2A44 |
| CHECK YOURSELF, ✅ CHECK YOUR ANSWER, BEFORE YOU FINISH | #E8F4EC | #2E8B57 (label); ☐ before each checklist line |
| DID YOU KNOW?, HEADS UP | #FFF6E0 | #D99A00 bar, #B07A00 label |
| LOCK IN, THEN CHECK | #FDECEC | #C0392B |

**✅ CHECK YOUR ANSWER** sends students to the lesson page: "When Question 3 is done (not before), open the Lesson 1 page and click **Check: Blorp**. Don't erase your answer. If you missed it, add one sentence to Question 3 explaining what you see now." The check's name must match its `label` in `grades/g<N>.js`. Use **LOCK IN, THEN CHECK** when students should commit to an answer before seeing it.

## Unit colors

Each unit's colors match its theme in `General/website/course.js`, so the guide and its lesson page look alike. Purple uses CFDA's exact values.

| Theme | Main (banners, title) | Light | Box tint | Line | Deep (big idea) |
| --- | --- | --- | --- | --- | --- |
| blue | #1F5FA8 | #E3EDF8 | #F4F7FB | #CEDCEC | #154172 |
| green | #2E7D32 | #E5F2E5 | #F5F8F5 | #D1E2D2 | #1F5522 |
| teal | #13807A | #E0F2F1 | #F3F9F8 | #CBE3E2 | #0D5753 |
| orange | #B5520F | #FCEBDD | #FBF6F3 | #EFD9CA | #7B380A |
| purple | #5B3FA0 | #EEE8F8 | #F7F5FB | #D5D0E3 | #3E2A73 |
| red | #B42B2B | #F9E3E1 | #FBF4F4 | #EED0D0 | #7A1D1D |

Grade 6: U1 blue, U2 green, U3 orange, U4 purple, U5 red. Grade 8: U1 blue, U2 purple, U3 teal, U4 orange.

## AI tags

CFDA puts one tag, in bold 9 pt capitals in the unit color, above every question: 🧠 YOUR OWN THINKING — no AI · 🤖 USE THE GEM · ✅ AI CAN HELP — answer in your own words. Make the guide with `Guide(…, ai=True)`; `g.question(…, tag='gem')` and `g.number(…, tag='help')` set a question's tag, and 🧠 is the default.

- **Grade 8** uses the tags. Its AI steps go through a **Gem**, a version of Gemini the teacher sets up and shares, not open Gemini chat. Name the Gem in the step, say exactly what to type, and ask students to record what it said. Gem instructions live in the "Grade 8 Gems" Doc in the 8th Grade folder, and each Gem's link goes in `GEMS` in `grades/g8.js` so it shows on the lesson page. Gems give hints and quizzes, never finished code.
- **Grades 6 and 7** leave the tags and the legend out, because students don't use AI tools.

## Writing

- **Get students doing, not just reading.** Wherever a real website or app fits, send students to it to build or test the idea: our lesson-page tools, Blockly Games, Code.org, Scratch, MakeCode, Google apps. Prefer free sites with no account (or the school Google login) that run on Chromebooks. The guide's questions then collect evidence from that work: the level reached, a screenshot (Ctrl + Shift + Show windows, then Ctrl + V into the box), a share link, or what happened when they ran it. Test the site on a student Chromebook before the lesson.
- Write to students in short, concrete sentences. Name buttons, menus and blocks exactly as they appear on screen.
- For a new computer task, give numbered steps at the point of use: where to click, what to make, how to save it, and what to check before moving on.
- When a guide needs a website tool (like the route tester), say where it is on the lesson page and what to record from it: the input used, the result shown, and what changed after a retry. Those go in **Before You Finish**.
- Required tasks each get their own numbered question or labeled table. Optional ones go in **Done Early?**.
- Sentence starters show the shape of a good answer, not the answer.

## Building a guide

1. Write a lesson file in `General/guides/` (copy `g6-u2-l1.py`) and run `python3 -I General/guides/<key>.py`. `guide.py` applies every style above, numbers the questions and picks the unit colors. `General/guide_template.html` shows each piece if you'd rather build by hand.
2. Upload it to Drive as a Google Doc (Drive `create_file` from the HTML, converted to `application/vnd.google-apps.document`) in the lesson's planning folder.
3. Make it pageless with 0.5 in margins: one Docs API `updateDocumentStyle` with `documentFormat.documentMode` PAGELESS and the four margins at 36 pt (or File › Page setup › Pageless). Check the result in Docs: banner colors, box borders and the checklist.
4. Add the registry row (Key, Course, Unit, Lesson, Title, TemplateId = the Doc's ID, Open FALSE, Mode solo) and the lesson in `grades/g<N>.js` with the same key, checks named as the guide names them, the guide's Parts as its `plan`, and every outside website the guide uses in `resources` (shown on the lesson page as **Websites for this lesson**). Add a `review` too: the Quick Review's big idea, a two-paragraph writeup of what students learned (student voice, key words in bold), and the Key Words table rows word for word. It shows as the **Study guide** on the lesson page and, collected, on the unit page.

## Before opening a guide to students

- Read it in order as a student. Every step has what it needs at that point, and every question has a response box.
- The guide, the lesson page and the registry row use the same key, check names and Part names.
- Open it from the lesson page with a test student account. The copy's title and folder are right, and reopening returns the same Doc.
- Changes to the master reach only new copies. Students who already opened the guide keep their version.
