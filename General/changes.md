# Changes

## 2026-12-02

- Started this change log for the grades 6–9 computer science hub.
- Reviewed the [CFDA site source](https://github.com/mrbroersma/cfda) as a design reference. Patterns to discuss include course → unit → lesson navigation, a prominent personal guide link, a timed class plan, self-checks, and a before-you-finish checklist.
- Site implementation is pending a planning discussion.

## 2026-12-02 · Local preview

- Built the grades 6–8 home, grade, unit, and topic pages using the supplied Middle School logo and school blues.
- Added four complete lesson pages for the Grade 6 programming pilot and marked the remaining lesson topics as planned.
- Open index.html to preview the site. The prototype uses static JavaScript and has no build step.

## 2026-12-02 · Grade 6 lesson draft

- Added a local Program Your Partner guide preview, with a grid exercise, debugging task, and matching website check.

## 2026-12-02 · Google Docs guide

- Replaced the HTML guide preview with a native Google Docs master in the shared drive. The lesson has a draft assignment key for the future Apps Script connection.

## 2026-12-03 · Test Your Route

- Added a browser-based route tester to the Grade 6 pilot lesson and updated the Google Docs guide to use it for testing and debugging.

- Added three selectable route challenges after the original guide route.

- Added a fourth homepage card linking directly to the existing CFDA site.

## 2026-12-03 · Activity guide copy service

- Added a single Apps Script project for Grade 6–8 guide copies and a website link that activates when the school deployment URL is configured.

- Organized student copies by school year, grade, unit, and topic, with a semester level for Grade 8.

- Added Google Classroom roster lookup by grade and semester, with the spreadsheet roster available for unconfigured classes.

- Connected the Grade 6 Program Your Partner lesson to the school Apps Script deployment. The lesson now shows **Open my activity guide**. The pilot was verified with a second student.

- Added the unit and lesson code to new student document names, for example `Student Name - U2L1 Program Your Partner`.

- Added a Draw the Decision activity guide for Grade 6, Unit 2, Lesson 2. Students plan a recess decision, draw a flowchart, and test both paths with a partner.

- Updated Program Your Partner with a pageless guide, larger type, learning objectives, a vocabulary table, and space to record work on two required website routes. Aligned the lesson page with the revised guide and recorded the design guidelines in `AG_design.md`.

- Aligned Grade 6 Quarter 2 with the year overview. The unit page shows meeting ranges for six lessons, including two planned lessons, and reserves meetings 17–18 for flex time.

- Reorganized Grades 6–8 into numbered units and lessons in teaching order. Removed calendar pacing from the website and added the planned Grade 6 and 7 lessons from the course overviews.

- Published the Grade 6 daily guide sequence with 72 lesson entries across four units. Planned lesson pages describe what students will do, and existing lesson materials and guide links remain available.

- Updated Grade 6 to match the six-unit overview, with 66 instructional entries, 11 short quizzes during lessons, and six unit-test entries. Kept the existing activity guide links and bookmarks for lessons that moved into the new units.

## 2026-12-04 · Faster guide copies

- Rewrote the Grade 6–8 copy service so students no longer take turns. The registry, class rosters and lesson folder IDs are cached, and existing copies are found with one search of the Student Work drive. Copies made by the earlier version still reopen.
- Added a teacher page at `<web app URL>?admin` with a **Prepare copies** button that makes every rostered student's copy before class. Only the deploying account or `TEACHER_EMAIL` can use it.
- Made the script course-based so it can serve CFDA too. Courses (Grade 6, 7, 8, and CFDA in summer 2027) are rows in a new Courses tab that holds each course's name, folder, semester setting and Classroom IDs.
- Setup: add the Courses tab, move Classroom IDs from the `CLASSROOM_GRADE_*` script properties into it, add `Admin.html`, replace `Code.gs`, and deploy a new version. See the README's Test before class steps.

- Deployed with clasp as version 3, then version 4: deleting a copy or a lesson folder in Drive is now safe. The script checks that a remembered copy still exists, and makes a new copy or folder when one was deleted.

## 2026-12-04 · Repo and publishing

- Made the whole `cs_website` folder the `mrbroersma/computer_science` repo, organized into grade folders, `CFDA` and `General`. The old history is kept.
- The site now publishes from `General/website` through a GitHub Actions workflow (`.github/workflows/pages.yml`). Pages source is set to GitHub Actions. PDFs, zips and Word files stay out of the public repo.

## Workflow

1. Make and preview site changes in `General/website`.
2. Add a dated entry here describing the user-facing change and any setup or verification details someone needs later.
3. Commit and push to `main`. Changes under `General/website` publish to cs.dmcsemail.org within a minute or two.
4. Check the published site after the Publish website run finishes.
5. Apps Script changes deploy separately with clasp from `General/apps-script`.
