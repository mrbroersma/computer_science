# CS Hub To-Do List

Last updated 2026-12-04. **Deadline: early January 2027.** Grade 6 (starting at Unit 2) and the new Grade 8 Semester 2 cohort both start on the new system then. Grade 7 is on hold while you finish your own plans. CFDA moves into the one script in summer 2027.

## Decisions

- [x] **Grade 6 in January** starts at Unit 2 Algorithms. Units 2–5 must fit in Semester 2 (~36 meetings), so they need compressing (see Phase 2).
- [x] **Grade 8** Semester 2 cohort starts in January on the new system. Units 2 and 3 use Code.org AI Discoveries units (AI and Machine Learning Ch. 1; Creating Apps with Devices on micro:bit). Unit 1 Function Library is ours.
- [x] **Grade 7**: on hold; build nothing unless asked. (Possible later swap: Unit 5 → AI Discoveries "The Design Process".)
- [x] **Hosting for cs.dmcsemail.org.** Repo `mrbroersma/computer_science`; this folder is the repo. A GitHub Actions workflow publishes `General/website` on every push (set up 2026-12-04).
- [x] **Grade 6 compression (Option B, this semester)**: U2 9 · U3 11 · U4 Pixels folded into U5 as 3 lessons · U5 14 · Arcade Day 2 = 36 meetings. Next year runs the full overview.
- [x] **Start**: week of Jan 4, 2027 for Grades 6 and 8. No date-by-date pacing needed, just a ready sequence.
- [x] **Scope and sequence, Grade 6 to CFDA** (approved 2026-12-04): `General/scope_and_sequence.md`, plus a Google Doc copy in the course overview folder. Each topic has one home course; middle school builds, CFDA explains and judges. Proposed: G8 = U1 Code Studio 14 · U2 Machines That Learn 12 (selected Code.org AI/ML lessons) · U3 Apps with Devices 16 (Code.org 7b) · U4 Smart School Device capstone 24 · showcase 6. G7 U1/U2/U4 trimmed where CFDA U5/U3/U4 overlap.

---

## Phase 0: Make guide copies fast (before Grade 6 uses them class-wide)

### Why the copies are slow, and whether multiple scripts would help

Splitting into several scripts helps much less than it seems. Every deployment runs as your account, so they all share one set of per-user limits: about 30 simultaneous Apps Script executions and one Drive write-rate quota. The real costs are the steps each student waits through at click time:

1. Drive search for an existing copy (CFDA searches **all drives**, which is the slowest kind of search)
2. Copying the Doc (usually 3–8 seconds, longer for guides with many images)
3. A directory lookup for the student's name
4. Sharing the copy with the student
5. Opening the Registry spreadsheet and adding a Log row (spreadsheet writes queue behind each other when 25 students click at once)

**The middle school script is worse.** `General/apps-script/Code.gs` takes a **script-wide lock** in `doGet`. One student's copy has to finish before the next student's copy starts. With a class of 25, the last student can wait minutes or see "Guide is busy." It also re-reads the whole Copies sheet, re-pages the Classroom roster, and searches Drive for five folder levels on every click.

**The biggest fix is to make copies before class.** A "Prepare copies" button or a nightly trigger creates every rostered student's copy for the next lesson. Students who click during class then get a quick lookup and a link. **Long-term goal: one script for everything.** Grades 6–8 and CFDA share one Apps Script, one registry and one teacher page. Until CFDA merges in at the end of second semester, the middle school script is built so CFDA can slot in as another course.

### Middle school copy service (code written 2026-12-04; paste in and test)

- [x] Remove the script-wide lock. Students never wait on each other.
- [x] Cache the Assignments tab (1 min), class rosters (30 min) and lesson folder IDs (permanent).
- [x] Find existing copies with one Drive search scoped to the Student Work drive. Copies opened or prepared in the last 6 hours skip the search entirely.
- [x] Copies record never blocks a student; Prepare copies writes records in one batch.
- [x] **Prepare copies** button on the teacher page (`?admin`), teacher-only, safe to click again.
- [x] README updated (`General/apps-script/README.md`).
- [x] Script is course-based (Courses tab: 6, 7, 8, later CFDA) so CFDA can move over in the summer.
- [x] Courses tab and Mode column added to the Computer Science Assignment Registry (Classroom IDs stay in the script properties; the script still reads them).
- [x] Deployed 2026-12-04 with clasp as version 3 on the live URL (roll back: `clasp deploy -i <id> -V 2`).
- [ ] Test with a test student: open, reopen, denied account, Prepare copies then open (README → Test before class).
- [ ] Load test: open one lesson link with ~5 accounts at the same moment and note the times.
- [ ] Optional later: a nightly trigger that prepares copies for lessons marked `Prepare = TRUE`.

### CFDA

- [ ] In the CFDA Apps Script project, open **Executions** and check yesterday's run times. Confirm which step was slow before changing anything.
- [x] **Prepare copies** button written (`CFDA/apps-script/Prepare.gs` + `Admin.html`). Paste it in, deploy a new version, and test on one lesson. Decided: copies are *not* attached in Classroom, so students still open guides from the website.
- [x] Prepare.gs and Admin.html are live in the CFDA script (version 17). Version 18 (2026-12-05) also lets the exam row use Prepare copies and Grade now (Slides get no grade box; Classroom title "Semester Exam: Tech Consultant"). Roll back: `clasp deploy -i AKfycbzv__YIeeyJrUSW5Yn78beNYlgcox66W8vCB1RRMo1jxOm2bwaV1Yr5hqbbHilrqgbO -V 17`.
- [ ] Click Prepare copies for the exam the night before exam Day 1, and note how long it takes.
- [x] Exam grading: `cfda-exam-review` skill (~/.claude/skills) scores the slides into the Registry's Exam Review tab (Exam % = average of 6 slide rows); Claude Review rows pull Exam % by formula for Grade now. Paper checkpoints are separate daily grades, scanned and graded by hand.
- [ ] Note the end-of-semester fixes in Phase 6.

---

## Phase 1: Foundation for the hub site

- [x] Repo connected: this folder is `mrbroersma/computer_science`, pushing from this ThinkPad over SSH.
- [x] Restyle the site to match CFDA's design (2026-12-04): CFDA's CSS, header with logo and breadcrumbs, unit colors, lesson page steps. Data now lives in `course.js` and `grades/g6.js`, `grades/g8.js`; `curriculum.js` removed.
- [x] Website tab (key, open) added to the middle school registry, CFDA's format, filled by a formula (2026-12-04)
- [x] Website tab published as CSV and set as `STATUS_URL` in `course.js` (2026-12-04). Visit `#/preview` on a teacher Chromebook to see closed lessons.
- [x] Hub home page: Grade 6, Grade 7 (coming soon), Grade 8, and CFDA linking to cfda.dmcsemail.org (built with the restyle).
- [x] Hosting and DNS: cs.dmcsemail.org publishes `General/website` through GitHub Actions; verified live 2026-12-04.
- [x] ~~Rebuild `General/website/curriculum.js` from the course overviews.~~ Replaced by `grades/*.js`; add lessons there as each unit's lessons are finalized.
- [x] Key scheme: `g<grade>-u<unit>-l<lesson>` (for example `g6-u2-l3`); CFDA becomes `cfda-u<unit>-l<lesson>` when it moves over in summer 2027; projects are `<course>-u<unit>-project`. Renamed g6-q2-l1/l2 to g6-u2-l1/l2 on 2026-12-04 (nothing had been taught).
- [x] Guide format: `General/AG_design.md` rewritten to CFDA's format (no times), with `General/guide_template.html` and a template Doc in the course overview folder (2026-12-04).
- [x] Middle school registry: Settings (school year, semester; script v6 reads it), Courses, Assignments, Roster, Copies, Website (2026-12-04). Assignments split into Grade 6, Grade 7, Grade 8 tabs (script v7, 2026-12-05). Log and Grades tabs come with the grading work.

## Phase 2: Grade 6 (ready for January, starting Unit 2)

For each unit, the same checklist applies: **unit overview → lesson list → activity guide masters (General/AG_design.md) → registry rows → lesson pages → any web tools → quizzes → project and rubric → unit test → Classroom setup → test with a student account.**

### Unit 2: Algorithms and Flowcharts (in progress; 12 meetings; green)
- [x] Unit overview
- [x] L1 Program Your Partner guide, lesson page, and route tester
- [x] L2 Draw the Decision guide
- [x] Program Your Partner rebuilt in the CFDA format (2026-12-04; `General/guides/g6-u2-l1.py`, registry points to the new Doc)
- [x] Draw the Decision rebuilt; L3 Break It Down, L4 Say It Again (route tester now takes REPEAT loops) and L5 Plan Like a Programmer written, with lesson pages and registry rows, Open FALSE (2026-12-04)
- [x] Decide which of Lessons 6–12 make the 9-meeting Option B cut, then write them (2026-12-08: Lesson 6 More Than One Choice, then the 3-day project. Lessons 7–8 and Quiz 2 skipped this semester; Lesson 9's troubleshooting reading is folded into project Day 1)
- [x] Help Desk Flowchart project guide and rubric (2026-12-08; 3 meetings, `General/guides/g6-u2-project.py`, rubric at the end of the guide, registry row Open FALSE)
- [ ] Unit 2 quiz(es) and unit test (Google Forms, as with the CFDA Quiz Bank)
- [ ] Lesson pages for each lesson, with guide buttons wired to registry keys

### Unit 3: Coding Stories in Scratch (14 meetings)
- [ ] Review the unit overview and lesson list
- [ ] Activity guides: events, loops, if/else, variables, remix and credit, comments
- [ ] Scratch starter projects and example links on the lesson pages
- [ ] Interactive Story project guide, rubric, and playtest sheet
- [ ] Quizzes and unit test
- [ ] Decide how students submit Scratch work (share link in the guide, or a Scratch class studio)

### Catch-up block (week 18, 2 meetings)
- [ ] Catch-up page listing what to finish and how to check progress

### Unit 4: Pixels, Color and Binary / Sprite Studio (10 meetings)
- [ ] Review the unit overview and lesson list
- [ ] Web tools on lesson pages: pixel grid, binary/RGB/hex converter, "how a computer sees an image" demo (like the route tester)
- [ ] Activity guides and Sprite Studio project with a color key and an encode/rebuild partner task
- [ ] Quizzes and unit test
- [ ] Make sure the sprites can be imported into MakeCode Arcade for Unit 5

### Unit 5: Game Design in MakeCode Arcade (22 meetings)
- [ ] Review the unit overview and lesson list
- [ ] Activity guides: controls, score, win/lose, restart, test cases, playtesting, credits screen
- [ ] Arcade Game project guide, rubric, test-case template, and playtest form
- [ ] Quizzes and unit test
- [ ] Arcade Day plan (35–36): game gallery page and peer play sheet

### Unit 1: Digital Launch (8 meetings; next year's start)
- [ ] Review the unit overview. Use the typing, Drive and Docs lessons from the old curriculum.js (in git history)
- [ ] New Student Survival Guide project and rubric
- [ ] Typing baseline tracker that students revisit all year

### Grade 6 grading and review
- [ ] Middle school version of the `cfda-lesson-review` skill (percent, comments, flags → Claude Review tab)
- [ ] Middle school grading page (like CFDA Grading) that writes draft grades to Classroom. Add the registry's Grades and Log tabs with it.
- [ ] Grade weights from the course overview set up in Classroom

## Phase 3: Grade 8 (ready for the January cohort; work alongside Phase 2)

- [x] Grade 8 course overview rewritten for 4 days a week, 72 meetings, 4 units (2026-12-04)
- [ ] Pick the Code.org AI and Machine Learning lessons for Unit 2 (about 12 meetings: train a model in AI Lab and build it into an app; skip what CFDA Unit 1 covers)
- [x] Unit 1 Code Studio overview expanded to 14 lessons (2026-12-04)
- [ ] Unit 1 Code Studio: guides and lesson pages (MakeCode micro:bit, 14 meetings). L1–L3 done 2026-12-05 (Hello micro:bit, Loops Inside Loops, Two Conditions at Once), Open FALSE
- [ ] Unit 2 and Unit 3 unit overviews mapping each meeting to a Code.org lesson, plus our guides that wrap them (warm-up, keywords, evidence of Code.org work, wrap-up)
- [ ] Fold Code.org "Lesson 0: Intro to App Lab" into the first Code.org meeting
- [ ] Code.org class section for the cohort; Classroom IDs for Semester 2 in the Courses tab (Classroom S2); set Semester to 2 on the Settings tab

- [x] Meetings: 4 days a week, 45 minutes, about 72 meetings
- [x] Gemini on for Grade 8 through teacher-made Gems (Code Coach link in grades/g8.js). Still update the AI policy wording
- [ ] Unit overviews (CFDA format) from the Grade 8 course overview
- [ ] Unit 1 guides, pages, quiz and project ready before the cohort's first day
- [ ] The remaining units, following the Phase 2 checklist

## Christmas break: one grading page for Semester 2

- [ ] Grade CFDA lessons from the middle school teacher page (switch at the start of Semester 2, when CFDA gets a new class and new Classroom assignments). Students keep using cfda.dmcsemail.org and CFDA's own script; only grading moves, and CFDA's live script isn't changed.
  - A CFDA tab on the teacher page listing lessons from the CFDA registry, with Grade now.
  - A CFDA Grade now that finds copies by CFDA's file properties and uses CFDA's roster tab (Excused, joined-late rule), writing CFDA's own Grades and Claude Review tabs.
  - Classroom drafts for the new Semester 2 CFDA class (a script can only grade Classroom assignments it created).
  - Quizzes: read CFDA's quiz grading and decide whether to move it now or keep grading quizzes on the CFDA page for now.
  - After it works, stop grading CFDA lessons on the old CFDA page (both pages would write the same Grades tab).

## Phase 4: Grade 7 (on hold)

- [ ] When Grade 7 resumes, apply the scope and sequence changes to its overview: U1 project → sensor experiment (measuring, accuracy, calibration); U2 drop the internet route trace; U4 personal choices only

- [ ] Unit overviews (CFDA format) from the Grade 7 course overview
- [ ] Each unit following the Phase 2 checklist (guides, pages, tools, quizzes, projects, tests)
- [ ] Set the `CLASSROOM_GRADE_7` property and test the copy service with a Grade 7 account
- [ ] Have everything ready for the start of next school year at the latest

## Phase 5: Polish and maintenance

- [ ] Accessibility pass on the site (contrast, keyboard use, alt text) and the guides (13 pt minimum)
- [ ] Teacher-only page: links to the registry, grading pages, Drive folders, and the Prepare copies button
- [ ] AI concepts woven into Grades 6–7 where they fit (Unit 4 image recognition is already planned)
- [ ] Indiana CS standards alignment table for each grade (from the standards PDF)
- [ ] Keep changes.md updated with each change

## Phase 6: End of second semester (CFDA, and the move to the next school year)

- [ ] Apply the speed fixes to CFDA: scope `findCopy_` to the single drive, take Log writes off the click path, keep the pre-maker, and consider caching name lookups longer
- [ ] **Merge CFDA into the one script.** Make the middle school script course-based (6, 7, 8, CFDA) instead of grade-based, then bring over CFDA's group copies, Claude review grading, Classroom draft grades, quizzes and per-semester terms
- [ ] Move CFDA's registry rows, Settings, Grades and Roster tabs into the combined registry, or point the script at both
- [ ] Make sure existing CFDA copies still reopen (same `cfda` / `term` / user-tag keys) and existing Classroom assignments keep receiving grades
- [ ] Switch cfda.dmcsemail.org's Start links to the combined web app URL, then retire the old CFDA deployment
- [ ] Restyle any CFDA pieces you want to change
- [ ] Term rollover for 2027–28: School year on both registries' Settings tabs, new Classroom course IDs, roster refresh, and archiving 2026–27 student work
- [ ] Review Grade 6 Units 2–5 based on how this year went, and revise the guides before next year
