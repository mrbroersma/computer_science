# Computer Science activity guide copy service

Use one school-owned Apps Script deployment and one private spreadsheet for all three grades. Each website lesson passes an assignment key. The registry selects the template and the roster supplies the student's name and verifies enrollment for the grade.

## Private spreadsheet

Create these tabs with the headers in the order shown. Do not publish the spreadsheet or share it with students.

| Tab | Header row |
| --- | --- |
| Assignments | Key, Grade, Unit, Lesson, Title, TemplateId, Open |
| Roster | Email, Name, Grade |
| Copies | Term, Key, Email, FileId |

For the pilot, add this row in Assignments. Replace the template placeholder with the ID from the master Google Doc in Grade 6 → Unit 2. Use a checkbox or the literal TRUE when ready to allow new copies.

| Key | Grade | Unit | Lesson | Title | TemplateId | Open |
| --- | --- | --- | --- | --- | --- | --- |
| g6-q2-l1 | 6 | 2 | 1 | Program Your Partner | Paste master Doc ID | FALSE |

Enter one roster row per student and grade. Before starting Grade 8, add a Semester header to column D of Roster and put 1 or 2 on each Grade 8 roster row. Keep assignment keys unique across grades, stable across terms, and lowercase. Keep roster and copy records private. The Copies tab should start with headers only. Apps Script fills it and uses it to reopen copies. Closing a guide blocks new copies while students on the roster can still reopen existing work for the current term.

## Use Google Classroom for the roster

From Apps Script, run `listMyClassroomCourses` as the deploying teacher and view the execution log for course IDs. Add the relevant script properties:

| Grade or cohort | Script property |
| --- | --- |
| Grade 6 | `CLASSROOM_GRADE_6` |
| Grade 7 | `CLASSROOM_GRADE_7` |
| Grade 8, Semester 1 | `CLASSROOM_GRADE_8_SEMESTER_1` |
| Grade 8, Semester 2 | `CLASSROOM_GRADE_8_SEMESTER_2` |

Use comma-separated IDs if a grade or cohort has multiple sections. A configured cohort checks Classroom enrollment and uses the Classroom display name. The script uses the Roster tab only for cohorts that have no Classroom course IDs. If Classroom access fails for a configured course, check the deploying teacher's permissions and review the execution log.

## Deploy the pilot

1. Create a standalone Apps Script project while signed in to the school account. Add Code.gs and the manifest. Keep the Advanced Drive and Classroom services enabled.
2. In Project Settings, set script properties `REGISTRY_ID`, `STUDENT_WORK_FOLDER_ID`, `SCHOOL_DOMAIN` (for example, `dmcsemail.org`), and `TERM` (the school-year folder name, exactly `2026–27` for the current setup). Set `GRADE_8_SEMESTER` to `1` or `2` when you start Grade 8. Optionally set `TEACHER_EMAIL` if the teacher is different from the deploying account. Use a restricted student-work folder where students do not inherit access to each other's files. The deploying account needs permission to copy the templates, create files in the destination, and share individual copies.
3. Deploy as a web app that executes as the deploying account with domain-only access. Test the `/exec?a=g6-q2-l1` URL first with a rostered school test account. Verify a named copy, teacher and student access, reopening the same document, and denial for an account without a roster row. Confirm that a second test student cannot see the first student's copy.
4. Set `guideWebAppUrl` in curriculum.js to the deployed `/exec` URL and publish the website change. The pilot lesson will show **Open my activity guide**. Add other lessons by setting their `guideKey` and creating matching registry rows.

The template stays in the lesson's planning folder. Student copies go under Student Work → school year → grade → unit → topic. Grade 8 adds Semester 1 or Semester 2 between grade and unit, and uses separate copy records per semester. A Lesson value of 1 gives the topic folder the name `Lesson 1 - <Title>`. Older keys ending in `-l1` use the same name when the Lesson column is blank. Other assignments use their title. Future folders are created as students open guides. The pilot covers individual guides.
