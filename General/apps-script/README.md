# Computer Science activity guide copy service

One school-owned Apps Script deployment and one private registry spreadsheet serve every course. Grades 6, 7 and 8 use it now. CFDA moves over in the summer of 2027 as one more row in the Courses tab (see **Moving CFDA over** below). Each website lesson passes an assignment key. The registry selects the template and course, and the course roster supplies the student's name and verifies enrollment.

## Private spreadsheet

Create these tabs with the headers shown. Headers are matched by name, so column order doesn't matter. Do not share the spreadsheet with students or publish it, except for the Website tab (see below).

| Tab | Header row |
| --- | --- |
| Settings | Setting, Value, What it does |
| Courses | Course, Name, Folder, Semesters, Classroom, Classroom S2 |
| Grade 6, Grade 7, Grade 8 | Key, Unit, Lesson, Title, TemplateId, Open, Mode (one guides tab per course, named like its Name in Courses) |
| Roster | Email, Name, Course, Semester |
| Copies | Term, Key, Email, FileId |
| Website | key, open (filled by a formula; see below) |

**Settings**: the school year and semester, which the teacher changes here instead of in Project Settings. Read within a minute of a change.

| Setting | Value | What it does |
| --- | --- | --- |
| School year | 2026-2027 | The year folder in Student Work. Must match the existing folder's name exactly. |
| Semester | 1 | 1 or 2, for semester courses (Grade 8, and CFDA later) |

Rows below these hold the new-semester and new-year checklists; the script ignores them.

**Courses**: one row per course.

| Course | Name | Folder | Semesters | Classroom | Classroom S2 |
| --- | --- | --- | --- | --- | --- |
| 6 | Grade 6 | | FALSE | Classroom course IDs | |
| 7 | Grade 7 | | FALSE | Classroom course IDs | |
| 8 | Grade 8 | | TRUE | Semester 1 IDs | Semester 2 IDs |

- **Course** is the short code used in keys and the Roster tab.
- **Name** is shown on the teacher page and is the name of the course's guides tab (`Grade 6` → the Grade 6 tab). **Folder** is the course folder's name in Student Work. Leave it blank to use Name. Keep `Grade 6` for Grade 6 so existing copies stay in the same folder.
- **Semesters** is TRUE when a new group of students takes the course each semester. Those courses use **Semester** from the Settings tab, get a Semester 1 or Semester 2 folder, and keep separate copies each semester.
- **Classroom** holds comma-separated Google Classroom course IDs (Semester 1 for semester courses). **Classroom S2** holds Semester 2 IDs. When a cell is blank, the script uses the matching script property from earlier versions (`CLASSROOM_GRADE_6`, `CLASSROOM_GRADE_8_SEMESTER_1`, …). With neither, it uses the Roster tab for that course.

**Grade 6, Grade 7, Grade 8** (the guides tabs): one row per guide, on its course's tab. The tab sets the course, so there is no Course column.

| Key | Unit | Lesson | Title | TemplateId | Open | Mode |
| --- | --- | --- | --- | --- | --- | --- |
| g6-u2-l1 | 2 | 1 | Program Your Partner | master Doc ID | TRUE | solo |

Name keys `<course>-u<unit>-l<lesson>`: `g6-u2-l3` for Grade 6, and `cfda-u1-l1` for CFDA once it moves over. A unit project has no lesson number: key `g8-u1-project`, Lesson left blank. It sorts after the unit's lessons on the teacher page and gets its own folder named after its Title. Keep keys unique across all courses, stable once students have copies, and lowercase. Mode is `solo` (or blank). `group` is reserved for CFDA's group guides, which move over in the summer; until then, group rows are listed but can't be opened or prepared. Use a checkbox or the literal TRUE in Open to allow new copies. Closing a guide blocks new copies, but students can still reopen their existing work for the current term. A single older **Assignments** tab (with a Course or Grade column) is still read after the course tabs, if one exists. The 2026-12-05 split left it hidden as **Old Assignments**, which the script ignores; delete it once the teacher page looks right. To roll back to script version 6, rename it back to Assignments.

**Roster**: only for courses without Classroom IDs. One row per student per course. Fill Semester (1 or 2) only for semester courses. A Grade column works in place of Course.

**Copies**: start with headers only. The script adds a row for every copy as your record. Reopening uses the key stored on each copy, not this tab.

**Website**: tells cs.dmcsemail.org which lessons are open. It has the same format as CFDA's Website tab, so the CFDA site can read it after the move. Row 1 is `key | open | | note`. A2 holds one formula, and the script never reads this tab:

```
=LET(k, {'Grade 6'!A2:A; 'Grade 7'!A2:A; 'Grade 8'!A2:A}, o, {'Grade 6'!F2:F; 'Grade 7'!F2:F; 'Grade 8'!F2:F}, IFERROR(FILTER({LOWER(k), IF(UPPER(TO_TEXT(o))="TRUE","TRUE","FALSE")}, k<>"")))
```

It assumes Key is column A and Open is column F of each guides tab. Add a course's tab to both lists when you add a course (CFDA in the summer), and fix the formula if you move those columns. Publish **only this tab** to the web as CSV (File › Share › Publish to web) and put the link in `STATUS_URL` in `cs/course.js` of the bro repo (Websites/new-site/bro). Publishing one tab doesn't expose the rest of the spreadsheet.

## Use Google Classroom for the roster

From Apps Script, run `listMyClassroomCourses` as the deploying teacher and view the execution log for course IDs. Paste them into the Courses tab. A course with Classroom IDs checks Classroom enrollment and uses the Classroom display name. Class lists are cached for 30 minutes, and a student added in the last 30 minutes is checked against the live list. If Classroom access fails for a configured course, check the deploying teacher's permissions and review the execution log.

## Deploy

1. Create a standalone Apps Script project while signed in to the school account. Add `Code.gs`, `Admin.html` (File → New → HTML, name it `Admin`), and the manifest. Keep the Advanced Drive and Classroom services enabled.
2. In Project Settings, set script properties `REGISTRY_ID`, `STUDENT_WORK_FOLDER_ID`, `SCHOOL_DOMAIN` (for example, `dmcsemail.org`), The school year and semester come from the registry's Settings tab. The `TERM` and `SEMESTER` script properties (and the older `GRADE_8_SEMESTER`) are used only when those cells are blank. Optionally set `TEACHER_EMAIL` if the teacher is different from the deploying account. Use a restricted student-work folder where students do not inherit access to each other's files. The deploying account needs permission to copy the templates, create files in the destination, and share individual copies.
3. Deploy as a web app that executes as the deploying account with domain-only access. After any code change, use **Deploy → Manage deployments → Edit → New version** so the live URL runs the new code. The URL stays the same.
4. Set `SCRIPT_URL` in `cs/course.js` of the bro repo (Websites/new-site/bro) to the deployed `/exec` URL. Add lessons in `cs/grades/g<N>.js` there with a `key` that matches a registry row.

## Teacher page and Prepare copies

Open `<web app URL>?admin` while signed in as the deploying account (or `TEACHER_EMAIL`). Everyone else sees "Teachers only", and the page's server functions check again, so students can't run them from the browser console.

The page has a tab for each course in the Courses tab and lists its lessons with their Open status and how many copies exist this term. **Prepare copies** makes every rostered student's copy ahead of class, so students who click **Open my activity guide** get their guide right away. Students who already have a copy are skipped, so a second click fills in new students or anyone missed. It stops before Google's 6-minute limit and asks you to click again if needed. Prepare copies close to when you teach a lesson: a prepared copy opens even while the lesson is closed.

## Grading (Grading.gs, ported from CFDA)

1. Ask Claude in chat to review a lesson ("review g8-u1-l1"). Claude (the `cs-lesson-review` skill) writes a Score %, a comment for the student and flags for you to the **Claude Review** tab.
2. Click **Grade now** next to the lesson on the teacher page. Each student gets Claude's score, or the Override % you typed. The grade goes in a box at the top of the student's guide and in the course's Grades tab (`Grades Grade 8 S1 2026-2027`). Students in the class with no copy get 0% "Not started". A copy Claude hasn't reviewed stays ungraded and is listed.
3. Grades of 70% and up never change on a later review. Type a number in **Override %** (or EX to excuse), then click Grade now again.
4. With **Classroom grades** = Yes on the Settings tab, Grade now also creates a Classroom assignment for the lesson (out of 100, in a "Unit N" topic) and posts draft grades. Students see them only after you click Return.

Grading needs three extra permissions (editing Docs for the grade box, Classroom coursework and topics). After updating the script, run `authorizeGrading` once from the Apps Script editor and approve them **before** deploying the new version, or the web app stops working until you do.

## How it stays fast

- Students never wait on each other. Only two clicks from the same student (a double click or two tabs) wait for each other.
- A copy opened or prepared in the last 6 hours opens without any Drive search. Older copies are found with one search of the Student Work drive, using the key stored on each copy. Copies made by earlier versions of the script still reopen.
- The guides tabs are cached for a minute, class rosters for 30 minutes, and each lesson folder's ID permanently. A student added to Classroom in the last 30 minutes is checked against the live roster.
- Writing the Copies record never blocks a student. Prepare copies writes all its records at once.

## Test before class

1. Open a lesson link with a rostered test account. Check the copy's name and folder, that the student and teacher can edit it, and that the link reopens the same Doc.
2. Confirm that an account without a roster row is denied and that a second test student cannot see the first student's copy.
3. Click **Prepare copies** for that lesson, then open the lesson link with another test account. It should open the prepared copy right away and not create a second one.
4. Load test: open the same lesson link with several accounts at the same moment and note how long each one takes.

The template stays in the lesson's planning folder. Student copies go under Student Work → school year → course folder → unit → topic. Semester courses add Semester 1 or Semester 2 between the course and unit folders, and keep separate copies per semester. Each copy stores its course, assignment key, term and student email (`m0`, the same field CFDA's grading uses), so grading can find copies without the Copies tab. A Lesson value of 1 gives the topic folder the name `Lesson 1 - <Title>`. Older keys ending in `-l1` use the same name when the Lesson column is blank. Other assignments use their title. Folders are created the first time a copy is made for a lesson.

## Moving CFDA over (summer 2027)

Built for a new school year, so 2026–27 CFDA copies don't need to reopen in the combined script.

1. Add a Courses row: `cfda | CFDA | CFDA | TRUE | Semester 1 IDs | Semester 2 IDs`. Course code `cfda` was chosen 2026-12-04.
2. Make a **CFDA** guides tab (same headers as Grade 6) and add it to the Website formula. Copy CFDA's Registry rows into it, its `short` name as Title, and its `mode` as Mode. Rename keys to the shared scheme: `u1l1` → `cfda-u1-l1`, `u1project` → `cfda-u1-project`, `exam` → `cfda-exam`. A new school year means no old copies depend on the old keys.
3. Update the keys in CFDA's site (`units/*.js`, `quizzes.js`, `exam.js`) to match. Point its `SCRIPT_URL` at this web app and its `STATUS_URL` at this registry's published Website tab.
4. Open and close CFDA lessons on the teacher page, not with the Unit tab checkboxes in CFDA's registry.
5. Port CFDA's extra features into this script: group copies (Group.html), and quizzes (grading, the grade box and Classroom draft grades are already in Grading.gs). Point the CFDA lesson review skill at this registry's Claude Review tab, or use `cs-lesson-review`.
6. Test with a student account, then retire the old CFDA deployment.
