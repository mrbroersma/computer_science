// Computer Science activity guides — one script for every course.
//
//   Students:  <web app URL>?a=<assignment key>   (the "Open my activity guide" button on the website)
//   Teacher:   <web app URL>?admin                (only you can use it; has the Prepare copies button)
//
// Courses are rows in the registry's Courses tab: Grades 6, 7 and 8 now, and CFDA when it moves over
// in the summer. Nothing in this file is specific to one grade, so adding CFDA is a registry change
// plus porting CFDA's extra features (group copies, Claude review grading, Classroom grades, quizzes).
//
// Students never wait on each other. The registry, class rosters and folder IDs are cached, and the
// teacher page can make every student's copy before class, so a click in class only has to find it.
// Keep the registry spreadsheet private; it holds the roster and copy records.

const FOLDER_TYPE = 'application/vnd.google-apps.folder';
const CACHE_SECONDS = 21600;                 // 6 hours, the longest CacheService allows
const REGISTRY_SECONDS = 60;                 // registry edits show up within a minute
const ROSTER_SECONDS = 1800;                 // class lists are re-read every 30 minutes
const PREPARE_TIME_LIMIT = 4.5 * 60 * 1000;  // stop before Google's 6-minute limit
const MAX_TRIES = 4;                         // automatic retries before showing an error


// ===== Web app entry point =====
function doGet(event) {
  const params = (event && event.parameter) || {};
  try {
    const settings = settings_();
    const email = Session.getActiveUser().getEmail().trim().toLowerCase();
    if (!email || email.split('@')[1] !== settings.SCHOOL_DOMAIN) {
      return page_('Use your school account', 'Sign in with your school Google account and open the guide again.');
    }
    if (params.admin !== undefined) return adminPage_(email);

    const key = String(params.a || '').trim().toLowerCase();
    if (!/^[a-z0-9-]{1,64}$/.test(key)) {
      return page_('Missing activity guide', 'Go back to the lesson and use Open my activity guide.');
    }
    const a = assignment_(key);
    if (!a) return page_('Guide unavailable', 'Ask your teacher for the activity guide.');
    // Teacher preview: the website adds &preview=1 while #/preview is on. Open the master guide itself,
    // since the teacher isn't on a roster and doesn't need a copy. Students never get this.
    if (params.preview !== undefined && isTeacher_(email) && a.mode !== 'quiz') {
      if (!a.templateId) return page_('No master guide yet', 'This registry row has no TemplateId.');
      return page_('Master guide (preview)', 'Opening the master guide. Edits here change it for every new copy.',
        'https://docs.google.com/document/d/' + encodeURIComponent(a.templateId) + '/edit', true);
    }
    if (a.mode === 'quiz') {
      if (!studentName_(a.course, email)) return page_('Quiz unavailable', 'Ask your teacher to check your class roster.');
      if (!a.open || !a.templateId) return page_('Quiz is closed', 'Your teacher will let you know when to start.');
      return page_('Your quiz', 'Opening your quiz. Work on your own: no AI, notes or other tabs.', quizUrl_(a), true);
    }
    const tag = copyTag_(a, email);

    // 1. A copy opened or prepared in the last 6 hours: no search, just a quick check that you
    //    haven't deleted it.
    const cache = CacheService.getScriptCache();
    const recent = recentCopy_(cache, tag);
    if (recent) return openPage_(recent, false);

    // 2. A copy made earlier: students can always reopen their own work.
    const existing = findCopy_(tag);
    if (existing) {
      ensureEditor_(existing.id, email);
      cache.put('cp_' + tag, JSON.stringify(existing), CACHE_SECONDS);
      return openPage_(existing, false);
    }

    // 3. A new copy, for students on the course roster while the guide is open.
    const name = studentName_(a.course, email);
    if (!name) return page_('Guide unavailable', 'Ask your teacher to check your class roster.');
    if (!a.open) return page_('Guide is closed', 'Your teacher will let you know when you can start.');
    if (a.mode !== 'solo') return page_('Guide unavailable', 'Ask your teacher for this guide.');   // group guides: summer

    // Only one copy at a time for the SAME student (a double click or two tabs).
    // Different students never wait on each other.
    if (cache.get('mk_' + tag)) return waitPage_(key, params.try);
    cache.put('mk_' + tag, '1', 60);
    try {
      const file = makeCopy_(a, name, email, tag, true);
      cache.put('cp_' + tag, JSON.stringify(file), CACHE_SECONDS);
      cache.remove('mk_' + tag);
      return openPage_(file, true);
    } catch (err) {
      cache.remove('mk_' + tag);
      console.error(key + ' ' + email + ': ' + err.message);
      return waitPage_(key, params.try);
    }
  } catch (error) {
    console.error(error.message);
    return page_('Couldn’t open the guide', 'Try again in a moment. If it still won’t open, ask your teacher.');
  }
}


// ===== Settings and registry =====
// Script properties: REGISTRY_ID, STUDENT_WORK_FOLDER_ID, SCHOOL_DOMAIN, and optionally TEACHER_EMAIL.
// The school year and semester come from the registry's Settings tab (Setting | Value), so the teacher can
// change them in the sheet. The TERM and SEMESTER script properties are only a fallback for blank cells.
let settingsMemo_ = null;
function settings_() {
  if (settingsMemo_) return settingsMemo_;
  const s = PropertiesService.getScriptProperties().getProperties();
  if (!s.REGISTRY_ID || !s.STUDENT_WORK_FOLDER_ID || !s.SCHOOL_DOMAIN) {
    throw new Error('Set REGISTRY_ID, STUDENT_WORK_FOLDER_ID and SCHOOL_DOMAIN in Project Settings.');
  }
  const tab = {};
  try {
    rows_('Settings', 60, s.REGISTRY_ID).forEach(row => { tab[row.Setting] = (row.Value || '').replace(/["']/g, '').trim(); });
  } catch (err) { /* no Settings tab: use the script properties */ }
  s.TERM = tab['School year'] || s.TERM || '';
  s.SEMESTER = tab['Semester'] || s.SEMESTER || s.GRADE_8_SEMESTER || '';   // GRADE_8_SEMESTER is the older name
  s.CLASSROOM_GRADES = tab['Classroom grades'] || s.CLASSROOM_GRADES || '';  // Yes: Grade now also posts draft grades
  if (!s.TERM) throw new Error('Fill in School year on the registry\'s Settings tab.');
  settingsMemo_ = s;
  return s;
}

// Rows of a registry tab as objects keyed by header, cached briefly. With optional, a missing
// tab gives no rows (and that is cached too) instead of an error.
let registryMemo_ = null;
function rows_(name, seconds, registryId, optional) {
  const cache = CacheService.getScriptCache();
  const hit = cache.get('tab_' + name);
  if (hit) return JSON.parse(hit);
  if (registryId) registryMemo_ = null;
  const book = registryMemo_ || SpreadsheetApp.openById(registryId || settings_().REGISTRY_ID);
  if (!registryId) registryMemo_ = book;
  const sheet = book.getSheetByName(name);
  if (!sheet && !optional) throw new Error('Missing sheet: ' + name);
  let rows = [];
  if (sheet) {
    const [headers, ...values] = sheet.getDataRange().getDisplayValues();
    rows = values.filter(row => row[0].trim()).map(row =>
      Object.fromEntries(headers.map((header, index) => [header.trim(), row[index].trim()])));
  }
  try { cache.put('tab_' + name, JSON.stringify(rows), seconds); } catch (err) { /* too big to cache */ }
  return rows;
}

// Courses tab: Course | Name | Folder | Semesters | Classroom | Classroom S2
//   Course      the code used in the Roster tab: 6, 7, 8, CFDA
//   Name        shown on the teacher page, like Grade 6. Also the name of the course's guides tab
//   Folder      the course's folder under the school year in Student Work (defaults to Name)
//   Semesters   TRUE when a new group of students takes the course each semester (Grade 8, CFDA)
//   Classroom   Google Classroom course IDs, comma-separated (Semester 1 for semester courses)
//   Classroom S2  Semester 2 course IDs for semester courses
// Leave the Classroom cells blank to use the Roster tab instead.
function course_(code) {
  const settings = settings_();
  const row = rows_('Courses', REGISTRY_SECONDS).find(r => r.Course.toUpperCase() === String(code).toUpperCase());
  if (!row) throw new Error('Course ' + code + ' is not in the Courses tab.');
  const semesters = String(row.Semesters).toUpperCase() === 'TRUE';
  if (semesters && !/^[12]$/.test(settings.SEMESTER)) throw new Error('Set Semester to 1 or 2 on the registry\'s Settings tab.');
  const semester = semesters ? settings.SEMESTER : '';
  // Classroom IDs from the Courses tab, or from script properties like CLASSROOM_GRADE_6 and
  // CLASSROOM_GRADE_8_SEMESTER_1 (where earlier versions kept them) when the cell is blank.
  const property = 'CLASSROOM_' + (/^\d+$/.test(row.Course) ? 'GRADE_' : '') + row.Course.toUpperCase() +
                   (semester ? '_SEMESTER_' + semester : '');
  const ids = (semester === '2' ? row['Classroom S2'] : row.Classroom) || settings[property] || '';
  return {
    code: row.Course, name: row.Name || row.Course, folder: row.Folder || row.Name || row.Course, semester: semester,
    classroom: ids.split(',').map(id => id.trim()).filter(Boolean),
    term: semester ? settings.TERM + ' / Semester ' + semester : settings.TERM   // the copy record's term
  };
}

// One tab of guides per course, named like the course's Name in the Courses tab ("Grade 6", "Grade 7",
// "Grade 8", later "CFDA"): Key | Unit | Lesson | Title | TemplateId | Open | Mode
// The tab sets the course. Mode is solo or group; blank means solo. An older single Assignments tab
// (with a Course or Grade column) is still read, after the course tabs.
function assignmentTabs_() {
  return rows_('Courses', REGISTRY_SECONDS).map(c => ({ tab: c.Name || c.Course, course: c.Course }));
}

function assignmentRows_() {
  const seen = {};
  const out = [];
  const add = row => {
    const key = row.Key.toLowerCase();
    if (!seen[key]) { seen[key] = true; out.push(row); }
  };
  assignmentTabs_().forEach(t =>
    rows_(t.tab, REGISTRY_SECONDS, null, true).forEach(row => add(Object.assign({}, row, { Course: t.course }))));
  rows_('Assignments', REGISTRY_SECONDS, null, true).forEach(add);
  return out;
}

function assignment_(key) {
  const row = assignmentRows_().find(r => r.Key.toLowerCase() === key);
  return row ? toAssignment_(row) : null;
}

function toAssignment_(row) {
  const code = row.Course || row.Grade;
  const mode = (row.Mode || 'solo').toLowerCase();
  if (!code || !row.Unit || !row.Title || (!row.TemplateId && mode !== 'quiz')) return null;   // a quiz gets its Form from Build quiz
  return {
    key: row.Key,            // as typed, because copy keys made by earlier versions used it this way
    course: course_(code), unit: row.Unit, lesson: row.Lesson || (row.Key.match(/-l([1-9][0-9]*)$/) || [])[1] || '',
    title: row.Title, templateId: row.TemplateId || '',
    mode: mode, open: String(row.Open).toUpperCase() === 'TRUE'
  };
}

// The same key earlier versions stored on each copy, so copies made before this update still reopen.
function copyTag_(a, email) {
  return Utilities.base64EncodeWebSafe(Utilities.computeDigest(
    Utilities.DigestAlgorithm.SHA_256, JSON.stringify([a.course.term, a.key, email])));
}


// ===== Rosters =====
// { email: name } for a course this term. Uses Google Classroom when the course has Classroom IDs,
// otherwise the Roster tab (Email | Name | Course | Semester; a Grade column works in place of Course).
function roster_(course, fresh) {
  const cacheKey = 'roster_' + course.code + '_' + course.semester;
  const cache = CacheService.getScriptCache();
  if (!fresh) {
    const hit = cache.get(cacheKey);
    if (hit) return JSON.parse(hit);
  }
  const out = {};
  if (course.classroom.length) {
    course.classroom.forEach(courseId => {
      let pageToken;
      do {
        const page = Classroom.Courses.Students.list(courseId, {
          pageSize: 100, pageToken,
          fields: 'nextPageToken,students(profile(emailAddress,name(fullName)))'
        });
        (page.students || []).forEach(s => {
          const email = String(s.profile?.emailAddress || '').toLowerCase();
          if (email) out[email] = s.profile.name?.fullName?.trim() || email.split('@')[0];
        });
        pageToken = page.nextPageToken;
      } while (pageToken);
    });
  } else {
    rows_('Roster', ROSTER_SECONDS)
      .filter(r => String(r.Course || r.Grade).toUpperCase() === course.code.toUpperCase() &&
                   (!course.semester || r.Semester === course.semester) && r.Name)
      .forEach(r => { out[r.Email.toLowerCase()] = r.Name; });
  }
  try { cache.put(cacheKey, JSON.stringify(out), ROSTER_SECONDS); } catch (err) { /* too big to cache */ }
  return out;
}

// A rostered student's name, or ''. A student added to Classroom in the last 30 minutes
// isn't in the cached list yet, so a miss checks the live roster once.
function studentName_(course, email) {
  return roster_(course, false)[email] || roster_(course, true)[email] || '';
}

// Run this from the Apps Script editor to find the IDs of your active classes.
function listMyClassroomCourses() {
  let pageToken;
  do {
    const page = Classroom.Courses.list({ teacherId: 'me', courseStates: ['ACTIVE'], pageSize: 100, pageToken });
    for (const course of page.courses || []) {
      console.log([course.id, course.name, course.section].filter(Boolean).join(' | '));
    }
    pageToken = page.nextPageToken;
  } while (pageToken);
}


// ===== Finding and making copies =====
// The remembered copy for this tag, unless it has since been deleted or trashed in Drive.
function recentCopy_(cache, tag) {
  const hit = cache.get('cp_' + tag);
  if (!hit) return null;
  const file = JSON.parse(hit);
  if (!isGone_(file.id)) return file;
  cache.remove('cp_' + tag);
  return null;
}

function isGone_(id) {
  try {
    return Drive.Files.get(id, { supportsAllDrives: true, fields: 'trashed' }).trashed === true;
  } catch (err) {
    return true;     // deleted for good, or no longer reachable
  }
}

function findCopy_(tag) {
  const options = driveQuery_("appProperties has { key='csCopyKey' and value=" + driveString_(tag) + " } and trashed = false");
  options.fields = 'files(id,webViewLink)';
  options.pageSize = 5;
  const file = (Drive.Files.list(options).files || [])[0];
  return file ? { id: file.id, url: file.webViewLink } : null;
}

// Copies the template, shares it, and (when record is true) adds a row to the Copies tab.
// Each copy carries its course, key, term and student emails (m0, m1, … like CFDA) so grading can find them.
function makeCopy_(a, name, email, tag, record) {
  const settings = settings_();
  const folder = lessonFolder_(a);
  const title = name + ' - ' + (a.lesson ? 'U' + a.unit + 'L' + a.lesson + ' ' : '') + a.title;
  const copy = Drive.Files.copy({
    name: title,
    parents: [folder],
    appProperties: { csCopyKey: tag, csKey: a.key.toLowerCase(), csCourse: a.course.code, csTerm: a.course.term, m0: email }
  }, a.templateId, { supportsAllDrives: true, fields: 'id,webViewLink' });

  // A new file has no sharing yet, so add the permissions directly without checking first.
  const teacher = (settings.TEACHER_EMAIL || '').trim().toLowerCase();
  if (teacher && teacher !== Session.getEffectiveUser().getEmail().toLowerCase()) {
    Drive.Permissions.create({ type: 'user', role: 'writer', emailAddress: teacher }, copy.id,
      { supportsAllDrives: true, sendNotificationEmail: false });
  }
  Drive.Permissions.create({ type: 'user', role: 'writer', emailAddress: email }, copy.id,
    { supportsAllDrives: true, sendNotificationEmail: false });

  const row = [a.course.term, a.key, email, copy.id];
  if (record) {
    try {
      SpreadsheetApp.openById(settings.REGISTRY_ID).getSheetByName('Copies').appendRow(row);
    } catch (err) { console.error('Copies record: ' + err.message); }   // the record is for you; never block the student
  }
  return { id: copy.id, url: copy.webViewLink, row: row };
}

// Student Work / school year / course folder / [Semester N] / Unit N / Lesson N - Title
// The folder's ID is saved once it exists, so only the first copy of a lesson ever searches for or
// creates folders, and that short step is the only part where students take turns.
function lessonFolder_(a) {
  const props = PropertiesService.getScriptProperties();
  const pk = folderKey_(a);
  const saved = props.getProperty(pk);
  if (saved && !isGone_(saved)) return saved;       // a lesson folder you deleted gets made again
  const lock = LockService.getScriptLock();
  lock.waitLock(30000);
  try {
    const again = props.getProperty(pk);
    if (again && again !== saved && !isGone_(again)) return again;
    const settings = settings_();
    const year = folder_(settings.STUDENT_WORK_FOLDER_ID, settings.TERM);
    const course = folder_(year, a.course.folder);
    const cohort = a.course.semester ? folder_(course, 'Semester ' + a.course.semester) : course;
    const unit = folder_(cohort, 'Unit ' + a.unit);
    const id = folder_(unit, a.lesson ? 'Lesson ' + a.lesson + ' - ' + a.title : a.title);
    props.setProperty(pk, id);
    return id;
  } finally {
    lock.releaseLock();
  }
}

function folderKey_(a) {
  return 'f_' + a.course.term + '_' + a.key;
}

function folder_(parent, name) {
  const options = driveQuery_(driveString_(parent) + " in parents and trashed = false and mimeType = '" +
    FOLDER_TYPE + "' and name = " + driveString_(name));
  options.fields = 'files(id)';
  options.pageSize = 1;
  const found = (Drive.Files.list(options).files || [])[0];
  if (found) return found.id;
  return Drive.Files.create({ name, mimeType: FOLDER_TYPE, parents: [parent] }, null,
    { supportsAllDrives: true, fields: 'id' }).id;
}

// List options that search only the drive holding Student Work (much faster than every drive).
function driveQuery_(q) {
  const props = PropertiesService.getScriptProperties();
  let driveId = props.getProperty('STUDENT_WORK_DRIVE_ID');
  if (driveId === null) {
    driveId = Drive.Files.get(settings_().STUDENT_WORK_FOLDER_ID, { supportsAllDrives: true, fields: 'driveId' }).driveId || '';
    props.setProperty('STUDENT_WORK_DRIVE_ID', driveId);
  }
  const options = { q, supportsAllDrives: true, includeItemsFromAllDrives: true, corpora: driveId ? 'drive' : 'user' };
  if (driveId) options.driveId = driveId;
  return options;
}

function ensureEditor_(id, email) {
  const options = { supportsAllDrives: true, fields: 'nextPageToken,permissions(id,emailAddress,role,deleted)' };
  do {
    const result = Drive.Permissions.list(id, options);
    const match = result.permissions?.find(p => !p.deleted && p.emailAddress?.toLowerCase() === email);
    if (match) {
      if (!['owner', 'organizer', 'fileOrganizer', 'writer'].includes(match.role)) {
        Drive.Permissions.update({ role: 'writer' }, id, match.id, { supportsAllDrives: true });
      }
      return;
    }
    options.pageToken = result.nextPageToken;
  } while (options.pageToken);
  Drive.Permissions.create({ type: 'user', role: 'writer', emailAddress: email }, id,
    { supportsAllDrives: true, sendNotificationEmail: false });
}

function driveString_(value) {
  return "'" + String(value).replace(/\\/g, '\\\\').replace(/'/g, "\\'") + "'";
}


// ===== Teacher page (<web app URL>?admin) =====
// The page only loads for you, and every function it calls checks again on Google's server,
// so a student can't run them from the browser's developer console either.
function isTeacher_(email) {
  const teacher = (PropertiesService.getScriptProperties().getProperty('TEACHER_EMAIL') || '').trim().toLowerCase();
  return email === Session.getEffectiveUser().getEmail().toLowerCase() || (!!teacher && email === teacher);
}

function requireTeacher_() {
  if (!isTeacher_(Session.getActiveUser().getEmail().toLowerCase())) throw new Error('Teachers only.');
}

function adminPage_(email) {
  if (!isTeacher_(email)) return page_('Teachers only', 'This page is only for your teacher.');
  const settings = settings_();
  const tpl = HtmlService.createTemplateFromFile('Admin');
  tpl.term = settings.TERM + (settings.SEMESTER ? ' · Semester ' + settings.SEMESTER : '');
  tpl.sheetUrl = 'https://docs.google.com/spreadsheets/d/' + settings.REGISTRY_ID + '/edit';
  return tpl.evaluate().setTitle('CS Guides').addMetaTag('viewport', 'width=device-width, initial-scale=1');
}

// Called from Admin.html. Courses come in the order of the Courses tab.
function listAssignmentsForAdmin() {
  requireTeacher_();
  const cache = CacheService.getScriptCache();
  cache.remove('tab_Courses');
  cache.removeAll(['tab_Assignments'].concat(assignmentTabs_().map(t => 'tab_' + t.tab)));
  const props = PropertiesService.getScriptProperties().getProperties();
  const courses = rows_('Courses', REGISTRY_SECONDS).map(r => ({ code: r.Course, name: r.Name || r.Course }));
  const problems = [];
  const lessons = [];
  assignmentRows_().forEach(row => {
    let a;
    try { a = toAssignment_(row); } catch (err) { problems.push(row.Key + ': ' + err.message); return; }
    if (!a) { problems.push(row.Key + ': missing Course, Unit, Title or TemplateId.'); return; }
    if (a.mode === 'quiz') {   // no folder or copies: list it with its submissions
      lessons.push({ key: a.key.toLowerCase(), course: a.course.code, unit: Number(a.unit) || 0, lesson: 998,
        title: 'U' + a.unit + ' ' + a.title, open: a.open, solo: false, quiz: true, built: !!a.templateId, templateId: a.templateId, copies: quizResponses_(a) });
      return;
    }
    const folder = props[folderKey_(a)];
    lessons.push({
      key: a.key.toLowerCase(), course: a.course.code, unit: Number(a.unit) || 0, lesson: Number(a.lesson) || 999,
      title: 'U' + a.unit + (a.lesson ? 'L' + a.lesson : '') + ' ' + a.title,
      open: a.open, solo: a.mode === 'solo', quiz: a.mode === 'quiz', built: !!a.templateId, templateId: a.templateId,
      copies: a.mode === 'quiz' ? quizResponses_(a) : folder ? countCopies_(folder) : 0
    });
  });
  return { courses: courses, lessons: lessons, problems: problems };
}

function countCopies_(folder) {
  const options = driveQuery_(driveString_(folder) + ' in parents and trashed = false');
  options.fields = 'nextPageToken,files(id)';
  options.pageSize = 1000;
  let count = 0;
  do {
    const res = Drive.Files.list(options);
    count += (res.files || []).length;
    options.pageToken = res.nextPageToken;
  } while (options.pageToken);
  return count;
}

// Makes every rostered student's copy before class. Safe to click more than once:
// students who already have a copy are skipped.
function prepareCopies(key) {
  requireTeacher_();
  const started = Date.now();
  const a = assignment_(String(key || '').trim().toLowerCase());
  if (!a) throw new Error('No assignment called ' + key + ', or its row is missing a TemplateId.');
  if (a.mode !== 'solo') throw new Error('Group guides can’t be prepared ahead, because students choose their teammates.');
  const roster = roster_(a.course, true);
  const emails = Object.keys(roster).sort((x, y) => roster[x].localeCompare(roster[y]));
  if (!emails.length) throw new Error('No students on the ' + a.course.name + ' roster.');

  // Everyone who already has a copy, from one search of the lesson folder.
  const folder = lessonFolder_(a);
  const has = {};
  const options = driveQuery_(driveString_(folder) + ' in parents and trashed = false');
  options.fields = 'nextPageToken,files(appProperties)';
  options.pageSize = 1000;
  do {
    const res = Drive.Files.list(options);
    (res.files || []).forEach(f => { if (f.appProperties && f.appProperties.csCopyKey) has[f.appProperties.csCopyKey] = true; });
    options.pageToken = res.nextPageToken;
  } while (options.pageToken);

  const cache = CacheService.getScriptCache();
  const result = { made: 0, already: 0, left: 0, problems: [] };
  const records = [];
  emails.forEach(email => {
    const tag = copyTag_(a, email);
    if (has[tag] || recentCopy_(cache, tag)) { result.already++; return; }
    if (Date.now() - started > PREPARE_TIME_LIMIT) { result.left++; return; }
    if (cache.get('mk_' + tag)) { result.already++; return; }   // the student is opening it right now
    cache.put('mk_' + tag, '1', 60);
    try {
      const file = makeCopy_(a, roster[email], email, tag, false);
      records.push(file.row);
      delete file.row;
      cache.put('cp_' + tag, JSON.stringify(file), CACHE_SECONDS);
      cache.remove('mk_' + tag);
      result.made++;
    } catch (err) {
      cache.remove('mk_' + tag);
      result.problems.push(roster[email] + ': ' + err.message);
    }
  });
  if (records.length) {
    const sheet = SpreadsheetApp.openById(settings_().REGISTRY_ID).getSheetByName('Copies');
    sheet.getRange(sheet.getLastRow() + 1, 1, records.length, 4).setValues(records);
  }
  if (result.problems.length) {
    result.problems.push('Those students can still open the guide from the website, or click Prepare copies again.');
  }
  if (result.left) {
    result.problems.push('Ran out of time with ' + result.left + ' student' + (result.left === 1 ? '' : 's') +
                         ' left. Click Prepare copies again to finish.');
  }
  return result;
}


// ===== Pages =====
function openPage_(file, isNew) {
  const url = /^https:\/\/docs\.google\.com\//.test(file.url) ? file.url : '';
  if (!url) return page_('Couldn’t open the guide', 'Try again in a moment. If it still won’t open, ask your teacher.');
  return page_('Your activity guide',
    (isNew ? 'Your copy is ready.' : 'Here is your activity guide.') +
    ' Use the same lesson button any time to return to your work.', url, true);
}

// Shown while a copy is still being made, or if Google was busy. It tries again by itself a few times.
function waitPage_(key, tries) {
  const n = Number(tries) || 0;
  if (n >= MAX_TRIES) return page_('Couldn’t open the guide', 'Wait a minute and click the lesson button again. If it still won’t open, ask your teacher.');
  const url = ScriptApp.getService().getUrl() + '?a=' + encodeURIComponent(key) + '&try=' + (n + 1);
  return page_('One moment…', 'Your activity guide is being made. This page will try again in a few seconds.', url, false, 4000);
}

function page_(title, message, url, redirect, delay) {
  const href = url ? url.replace(/&/g, '&amp;').replace(/"/g, '&quot;') : '';
  const link = url ? '<p><a target="_top" href="' + href + '">' + (delay ? 'Try again now' : 'Open your Google Doc') + '</a></p>' : '';
  const go = url && (redirect || delay)
    ? '<script>setTimeout(function(){try{window.top.location.href=' + JSON.stringify(url) + ';}catch(e){}},' + (delay || 0) + ');</script>'
    : '';
  return HtmlService.createHtmlOutput(
    '<main style="max-width:40rem;margin:4rem auto;padding:1rem;font:18px system-ui">' +
    '<h1>' + title + '</h1><p>' + message + '</p>' + link + '</main>' + go
  ).setTitle(title).addMetaTag('viewport', 'width=device-width, initial-scale=1');
}
