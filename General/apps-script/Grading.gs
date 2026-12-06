// Grading: ported from CFDA's script, so CFDA can use it as is when it moves over.
//
//   1. Ask Claude in chat to review a lesson ("review g8-u1-l1"). Claude writes a Score % and a
//      comment for every copy to the registry's Claude Review tab.
//   2. Click "Grade now" next to that lesson on the teacher page (<web app URL>?admin). Each student
//      gets Claude's score, or your Override %. Nothing is scored by completion: a copy Claude hasn't
//      reviewed yet stays ungraded and is listed for you.
//   3. The grade goes in a box at the top of the student's guide and in the course's Grades tab
//      ("Grades Grade 8 S1 2026-2027"). With "Classroom grades" set to Yes on the Settings tab, it
//      also goes to Google Classroom as a DRAFT grade, which students see only after you click Return.
//
// Regrades: ask Claude to review again. Only grades under REGRADE_BELOW% can go up.
// Override %: a number you type in the Grades tab always wins. Type EX to excuse a student.
// Students on the class roster with no copy get 0% marked "Not started".

const REGRADE_BELOW = 70;                  // grades of this percent or more never change on a later review
const GRADE_MARK = '  📋 YOUR GRADE';
const GRADE_TIME_LIMIT = 5 * 60 * 1000;    // stop before Google's 6-minute limit

// Called from Admin.html.
function gradeAssignment(key) {
  requireTeacher_();
  const a = assignment_(String(key || '').trim().toLowerCase());
  if (!a) throw new Error('No assignment called ' + key + ', or its row is missing a TemplateId.');
  if (a.mode === 'quiz') return gradeQuiz_(a);
  const k = a.key.toLowerCase();
  const started = Date.now();
  const review = readClaudeReview_(k);
  if (!Object.keys(review).length) {
    return { graded: 0, kept: 0, overridden: 0, excused: 0, notStarted: 0, waiting: 0,
             problems: ['Claude hasn’t reviewed ' + k + ' yet, so nothing was graded. Ask Claude to “review ' + k +
                        '”, then click Grade now again.'] };
  }
  const files = listCopiesWithMembers_(a);
  const names = rosterNames_(a.course);
  const sheet = gradesSheet_(a.course);
  const book = readGrades_(sheet);
  const now = new Date();
  const summary = { graded: 0, kept: 0, overridden: 0, excused: 0, notStarted: 0, waiting: 0, problems: [] };
  const waiting = [];
  const nameOf = email => names[email] || { last: email.split('@')[0], first: '' };

  files.forEach(f => {
    if (Date.now() - started > GRADE_TIME_LIMIT) { summary.problems.push('Ran out of time. Click Grade now again to finish.'); return; }
    try {
      let boxResult = null;
      f.members.forEach(m => {
        const bk = k + '|' + m;
        const prev = book[bk] || {};
        const r = decideGrade_(prev, review[m]);
        if (!r) { waiting.push(nameOf(m).first + ' ' + nameOf(m).last); return; }   // not reviewed yet
        const n = nameOf(m);
        book[bk] = {
          assignment: k, last: n.last, first: n.first, email: m, percent: r.percent, source: r.source,
          comment: r.comment, missing: '', override: blank_(prev.override) ? '' : prev.override,
          firstGraded: prev.firstGraded || now, lastGraded: now, link: f.url
        };
        if (!boxResult) { boxResult = r; summary[r.status]++; }
      });
      if (boxResult && boxResult.status !== 'excused') writeGradeBox_(DocumentApp.openById(f.id), boxResult, now);
    } catch (err) {
      summary.problems.push(f.name + ': ' + err.message);
    }
  });

  // Students in the class now with no copy at all.
  if (Date.now() - started <= GRADE_TIME_LIMIT) {
    const has = {};
    files.forEach(f => f.members.forEach(m => { has[m] = true; }));
    Object.keys(names).forEach(email => {
      if (has[email]) return;
      const bk = k + '|' + email;
      const prev = book[bk] || {};
      const o = overrideOf_(prev);
      const n = names[email];
      book[bk] = {
        assignment: k, last: n.last, first: n.first, email: email,
        percent: o ? o.percent : 0, source: o ? o.source : 'Not started', missing: 'Not started',
        comment: o ? (prev.comment || '') : 'You haven’t started this guide yet. Open it from the class website and work through it.',
        override: blank_(prev.override) ? '' : prev.override,
        firstGraded: prev.firstGraded || now, lastGraded: now, link: ''
      };
      if (o) summary[o.status]++; else summary.notStarted++;
    });
  }
  if (waiting.length) {
    summary.waiting = waiting.length;
    summary.problems.push('Not graded yet (Claude hasn’t reviewed these copies): ' + waiting.sort().join('; ') +
                          '. Ask Claude to review ' + k + ' again, then click Grade now.');
  }
  writeGrades_(sheet, book);
  markReviewUsed_(k);

  if (/^(yes|true|on)$/i.test(settings_().CLASSROOM_GRADES || '')) {
    if (!a.course.classroom.length) {
      summary.problems.push('Classroom: no Classroom course ID for ' + a.course.name + ' in the Courses tab.');
    } else {
      try {
        const c = pushToClassroom_(a, book);
        summary.problems.push('Classroom: ' + c.posted + ' draft grade' + (c.posted === 1 ? '' : 's') +
                              ' updated. Review and return them in Classroom.');
      } catch (err) {
        summary.problems.push('Classroom: ' + err.message);
      }
    }
  }
  return summary;
}

function blank_(v) { return v === undefined || v === null || String(v).trim() === ''; }

// An Override % typed in the Grades tab: a number, or EX to excuse. null when there isn't one.
function overrideOf_(prev) {
  if (blank_(prev.override)) return null;
  if (/^ex/i.test(String(prev.override).trim())) return { percent: '', source: 'Excused', status: 'excused' };
  return { percent: Number(prev.override), source: 'Override', status: 'overridden' };
}

// Which grade a student gets, in this order:
//   1. Override % typed in the Grades tab (or EX)
//   2. Claude's score from the Claude Review tab (a grade of REGRADE_BELOW% or more never changes on a later review)
//   3. An earlier grade, kept as is
// Returns null when there is no grade yet (Claude hasn't reviewed the copy).
function decideGrade_(prev, rev) {
  const o = overrideOf_(prev);
  if (o) return Object.assign(o, { comment: rev && rev.comment ? rev.comment : (prev.comment || '') });
  const earlier = !blank_(prev.percent) && prev.source !== 'Not started' && prev.source !== 'Excused';
  const kept = earlier && Number(prev.percent) >= REGRADE_BELOW;
  if (rev && !blank_(rev.percent) && !kept) {
    return { percent: Number(rev.percent), source: 'Claude', status: 'graded', comment: Number(rev.percent) < 90 ? rev.comment : '' };
  }
  if (earlier) return { percent: Number(prev.percent), source: prev.source || 'Claude', status: 'kept', comment: prev.comment || '' };
  return null;
}


// ===== Copies and names =====
// Every copy of an assignment this term, with the students it belongs to (m0, m1, … on the file).
function listCopiesWithMembers_(a) {
  const options = driveQuery_("appProperties has { key='csKey' and value=" + driveString_(a.key.toLowerCase()) + " } and " +
                              "appProperties has { key='csTerm' and value=" + driveString_(a.course.term) + " } and trashed = false");
  options.fields = 'nextPageToken,files(id,name,webViewLink,appProperties)';
  options.pageSize = 200;
  const out = [];
  do {
    const res = Drive.Files.list(options);
    (res.files || []).forEach(f => {
      const p = f.appProperties || {};
      const members = ['m0', 'm1', 'm2', 'm3', 'm4'].map(m => String(p[m] || '').toLowerCase()).filter(Boolean);
      out.push({ id: f.id, name: f.name, url: f.webViewLink, members: members });
    });
    options.pageToken = res.nextPageToken;
  } while (options.pageToken);
  return out;
}

// { email: { first, last } } for everyone in the class now: from Google Classroom when the course
// has Classroom IDs, otherwise from the Roster tab (Name split at the last space).
function rosterNames_(course) {
  const out = {};
  if (course.classroom.length) {
    course.classroom.forEach(courseId => {
      let pageToken;
      do {
        const page = Classroom.Courses.Students.list(courseId, {
          pageSize: 100, pageToken, fields: 'nextPageToken,students(profile(emailAddress,name))'
        });
        (page.students || []).forEach(s => {
          const email = String(s.profile?.emailAddress || '').toLowerCase();
          const n = s.profile?.name || {};
          if (email) out[email] = { first: n.givenName || '', last: n.familyName || n.fullName || email.split('@')[0] };
        });
        pageToken = page.nextPageToken;
      } while (pageToken);
    });
  } else {
    const r = roster_(course, true);
    Object.keys(r).forEach(email => {
      const name = r[email], i = name.lastIndexOf(' ');
      out[email] = i === -1 ? { first: '', last: name } : { first: name.slice(0, i), last: name.slice(i + 1) };
    });
  }
  return out;
}


// ===== The box at the top of the student's guide =====
function tableText_(t) { return t.getText().replace(/\s+/g, ' ').trim(); }
function isGradeBox_(t) { return t.getNumRows() === 1 && t.getRow(0).getNumCells() === 1 && tableText_(t).indexOf(GRADE_MARK.trim()) === 0; }

function writeGradeBox_(doc, r, when) {
  const body = doc.getBody();
  body.getTables().forEach(t => { if (isGradeBox_(t)) t.removeFromParent(); });
  const msg = r.percent >= 95 ? 'Great work on this guide.'
            : r.percent >= 85 ? 'Nice work on this guide.'
            : r.percent >= 50 ? 'Part of this guide still needs work.'
            : 'Most of this guide still needs to be done.';
  const day = Utilities.formatDate(when, Session.getScriptTimeZone(), 'EEE, MMM d');
  const lines = [GRADE_MARK + ': ' + r.percent + '%    ·    checked ' + day, msg];
  if (r.comment && r.percent < 90) lines.push(r.comment);
  if (r.percent < REGRADE_BELOW) lines.push('Finish or fix your work. Your grade can go up the next time your teacher checks.');

  const t = body.insertTable(1, [[lines[0]]]);      // just below the Name line
  const cell = t.getCell(0, 0);
  cell.setBackgroundColor(r.percent < REGRADE_BELOW ? '#FFF6E0' : '#E8F4EC');
  cell.setPaddingTop(6).setPaddingBottom(6).setPaddingLeft(8).setPaddingRight(8);
  t.setBorderColor(r.percent < REGRADE_BELOW ? '#D99A00' : '#2E8B57');
  cell.getChild(0).asParagraph().editAsText().setBold(true).setFontSize(12).setForegroundColor('#1F2A44');
  for (let i = 1; i < lines.length; i++) {
    cell.appendParagraph(lines[i]).editAsText().setBold(false).setFontSize(10.5).setForegroundColor('#222222');
  }
  doc.saveAndClose();
}


// ===== Grades tab: one per course and term =====
const GRADE_COLS = ['Assignment', 'Last', 'First', 'Email', 'Percent', 'Source', 'Comment (under 90%)', 'Notes',
                    'Override %', 'First graded', 'Last graded', 'Link'];
const GRADE_FIELDS = ['assignment', 'last', 'first', 'email', 'percent', 'source', 'comment', 'missing',
                      'override', 'firstGraded', 'lastGraded', 'link'];

function gradesSheetName_(course) {
  return 'Grades ' + course.name + (course.semester ? ' S' + course.semester : '') + ' ' + settings_().TERM;
}

function gradesSheet_(course) {
  const ss = SpreadsheetApp.openById(settings_().REGISTRY_ID);
  const name = gradesSheetName_(course);
  let sh = ss.getSheetByName(name);
  if (!sh) {
    sh = ss.insertSheet(name);
    sh.getRange(1, 1, 1, GRADE_COLS.length).setValues([GRADE_COLS]).setFontWeight('bold');
    sh.setFrozenRows(1);
  }
  return sh;
}

// Reads by column name, so moved columns still read correctly.
function readGrades_(sh) {
  const book = {};
  const vals = sh.getDataRange().getValues();
  if (!vals.length) return book;
  const idx = {};
  vals[0].forEach((h, i) => { const c = GRADE_COLS.indexOf(String(h).trim()); if (c !== -1) idx[GRADE_FIELDS[c]] = i; });
  for (let r = 1; r < vals.length; r++) {
    const o = {};
    GRADE_FIELDS.forEach(f => { o[f] = idx[f] === undefined ? '' : vals[r][idx[f]]; });
    if (!o.assignment || !o.email) continue;
    o.email = String(o.email).toLowerCase();
    book[String(o.assignment).toLowerCase() + '|' + o.email] = o;
  }
  return book;
}

function writeGrades_(sh, book) {
  const rows = Object.keys(book).map(k => GRADE_FIELDS.map(f => blank_(book[k][f]) && book[k][f] !== 0 ? '' : book[k][f]));
  rows.sort((x, y) => String(x[0]).localeCompare(String(y[0]), undefined, { numeric: true }) ||
                      String(x[1]).localeCompare(String(y[1])) || String(x[2]).localeCompare(String(y[2])));
  sh.getRange(1, 1, Math.max(sh.getMaxRows(), 1), Math.max(sh.getLastColumn(), GRADE_COLS.length)).clearContent();
  sh.getRange(1, 1, 1, GRADE_COLS.length).setValues([GRADE_COLS]).setFontWeight('bold');
  if (rows.length) sh.getRange(2, 1, rows.length, GRADE_COLS.length).setValues(rows);
}


// ===== Claude Review tab (filled by Claude in chat) =====
// Assignment | Last | First | Email | Score % | Comment for student | Flags for you | Reviewed | Link | Used by Grade now
function reviewSheet_() {
  return SpreadsheetApp.openById(settings_().REGISTRY_ID).getSheetByName('Claude Review');
}

// { email: { percent, comment } } for one assignment; the newest review wins.
function readClaudeReview_(key) {
  const out = {};
  const sh = reviewSheet_();
  if (!sh) return out;
  const vals = sh.getDataRange().getValues();
  for (let r = 1; r < vals.length; r++) {
    const v = vals[r];
    if (String(v[0]).trim().toLowerCase() !== key || !v[3] || blank_(v[4])) continue;
    const email = String(v[3]).trim().toLowerCase();
    const when = v[7] instanceof Date ? v[7].getTime() : 0;
    if (!out[email] || when >= out[email].when) out[email] = { percent: Number(v[4]), comment: String(v[5] || ''), when: when };
  }
  return out;
}

// Ticks "Used by Grade now" on the review rows for this assignment.
function markReviewUsed_(key) {
  const sh = reviewSheet_();
  if (!sh || sh.getLastRow() < 2) return;
  const n = sh.getLastRow() - 1;
  const keys = sh.getRange(2, 1, n, 1).getValues();
  const used = sh.getRange(2, 10, n, 1).getValues();
  let changed = false;
  keys.forEach((row, i) => {
    if (String(row[0]).trim().toLowerCase() === key && used[i][0] !== true) { used[i][0] = true; changed = true; }
  });
  if (changed) sh.getRange(2, 10, n, 1).setValues(used);
}


// ===== Google Classroom: draft grades =====
// Google only lets a script grade Classroom assignments that the same script created, so the first
// Grade now for a lesson creates it in each of the course's classes (out of 100, in a "Unit N" topic,
// linking to the lesson page). Grades go in as DRAFTS: students see nothing until you click Return.
function pushToClassroom_(a, book) {
  const k = a.key.toLowerCase();
  const m = k.match(/^g(\d+)-u(\d+)(?:-l(\d+))?/);
  const pageUrl = 'https://cs.dmcsemail.org/' + (m ? '#/g' + m[1] + '/u' + m[2] + (a.lesson && m[3] ? '/l' + m[3] : '') : '');
  const title = 'U' + a.unit + (a.lesson ? ' L' + a.lesson : '') + ' ' + a.title;
  const props = PropertiesService.getScriptProperties();
  let posted = 0;
  a.course.classroom.forEach(courseId => {
    const pk = 'cw_' + courseId + '_' + k;
    let cwId = props.getProperty(pk);
    if (cwId) {
      try { Classroom.Courses.CourseWork.get(courseId, cwId); } catch (err) { cwId = null; }   // deleted in Classroom
    }
    if (!cwId) {
      cwId = Classroom.Courses.CourseWork.create({
        title: title,
        description: 'Your grade for this goes here. Your work is in your activity guide, which you open from the class website: ' + pageUrl,
        materials: [{ link: { url: pageUrl } }],
        maxPoints: 100, workType: 'ASSIGNMENT', state: 'PUBLISHED',
        topicId: topicId_(courseId, 'Unit ' + a.unit)
      }, courseId).id;
      props.setProperty(pk, cwId);
    }
    const emailById = {};
    let token;
    do {
      const res = Classroom.Courses.Students.list(courseId, { pageSize: 100, pageToken: token });
      (res.students || []).forEach(st => {
        if (st.profile && st.profile.emailAddress) emailById[st.userId] = String(st.profile.emailAddress).toLowerCase();
      });
      token = res.nextPageToken;
    } while (token);
    token = undefined;
    do {
      const res = Classroom.Courses.CourseWork.StudentSubmissions.list(courseId, cwId, { pageSize: 100, pageToken: token });
      (res.studentSubmissions || []).forEach(sub => {
        const row = book[k + '|' + emailById[sub.userId]];
        if (!row || blank_(row.percent)) return;
        const pct = Number(row.percent);
        if (sub.draftGrade === pct) return;
        Classroom.Courses.CourseWork.StudentSubmissions.patch({ draftGrade: pct }, courseId, cwId, sub.id, { updateMask: 'draftGrade' });
        posted++;
      });
      token = res.nextPageToken;
    } while (token);
  });
  return { posted: posted };
}

function topicId_(courseId, name) {
  let token;
  do {
    const res = Classroom.Courses.Topics.list(courseId, { pageSize: 100, pageToken: token });
    const hit = (res.topic || []).find(t => t.name === name);
    if (hit) return hit.topicId;
    token = res.nextPageToken;
  } while (token);
  return Classroom.Courses.Topics.create({ name: name }, courseId).topicId;
}

// Run this once from the Apps Script editor (pick authorizeGrading, click Run) after updating the
// script, so Google asks you to approve the new permissions: editing Docs (the grade box) and
// posting draft grades to Classroom.
function authorizeGrading() {
  const course = course_(rows_('Courses', REGISTRY_SECONDS)[0].Course);
  console.log('Grading is authorized. Grades tab for ' + course.name + ': ' + gradesSheetName_(course));
}
