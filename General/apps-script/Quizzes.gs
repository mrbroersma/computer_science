// Quizzes: Google Forms quizzes, built and graded the way CFDA's are.
//
//   1. Write the questions in the registry's Quiz Bank tab:
//      Key | Num | Type (MC or SHORT) | Question | A | B | C | D | Answer (A-D) | Points | Feedback
//   2. Add the quiz to the course's guides tab: Key (like g8-u1-quiz1) | Unit | Lesson (blank) |
//      Title (like Quiz 1) | TemplateId (blank: Build quiz fills it in) | Open | Mode = quiz
//   3. Click "Build quiz" on the teacher page. It makes the Form (or rebuilds the same Form, so its
//      link never changes) next to the unit's guides, and puts the Form's ID in TemplateId.
//   4. Check Open on the day of the quiz. Students click Start Quiz on the unit page of the website;
//      the script checks they're on the class roster and the quiz is open, then sends them to the Form.
//   5. When everyone is done, uncheck Open and click "Grade now". Multiple choice is scored by the Form.
//      Score short answers in the Form (Responses › Question) first. Students on the roster who never
//      submitted get 0% "Not taken" once the quiz is closed. An Override % (or EX) always wins.

// Teacher page: build or rebuild one quiz's Form from the Quiz Bank.
function buildQuiz(key) {
  requireTeacher_();
  const a = assignment_(String(key || '').trim().toLowerCase());
  if (!a || a.mode !== 'quiz') throw new Error('No quiz called ' + key + ' in the guides tabs (Mode must be quiz).');
  const k = a.key.toLowerCase();
  CacheService.getScriptCache().remove('tab_Quiz Bank');
  const rows = rows_('Quiz Bank', 1, null, true).filter(r => r.Key.toLowerCase() === k)
    .sort((x, y) => Number(x.Num) - Number(y.Num));
  if (!rows.length) throw new Error('No questions for ' + k + ' in the Quiz Bank tab.');

  let form = null;
  if (a.templateId) {
    try { form = FormApp.openById(a.templateId); } catch (err) { form = null; }   // deleted: make a new one
  }
  const title = (a.course.name + ' Unit ' + a.unit + ' ' + a.title).trim();
  if (form) {
    form.getItems().forEach(it => form.deleteItem(it));
  } else {
    form = FormApp.create(title);
    const folder = unitFolder_(a);
    if (folder) Drive.Files.update({}, form.getId(), null, { addParents: folder, supportsAllDrives: true });
    setTemplateId_(a, form.getId());
  }
  form.setTitle(title)
    .setDescription('Work on your own. No AI, notes or other tabs. Read each question carefully. You can submit once.')
    .setIsQuiz(true)
    .setCollectEmail(true)
    .setRequireLogin(true)
    .setLimitOneResponsePerUser(true)
    .setAllowResponseEdits(false)
    .setShowLinkToRespondAgain(false)
    .setShuffleQuestions(true)
    .setConfirmationMessage('Submitted. Close this tab and wait for directions.');

  rows.forEach(r => {
    const points = Number(r.Points) || 1;
    const fb = r.Feedback ? FormApp.createFeedback().setText(r.Feedback).build() : null;
    if (String(r.Type).toUpperCase() === 'SHORT') {
      const it = form.addParagraphTextItem().setTitle(r.Question).setPoints(points).setRequired(true);
      if (fb) it.setGeneralFeedback(fb);
    } else {
      const it = form.addMultipleChoiceItem().setTitle(r.Question).setPoints(points).setRequired(true);
      const answer = String(r.Answer).trim().toUpperCase();
      it.setChoices(['A', 'B', 'C', 'D'].filter(L => String(r[L] || '').trim() !== '')
        .map(L => it.createChoice(String(r[L]), L === answer)));
      if (fb) { it.setFeedbackForCorrect(fb); it.setFeedbackForIncorrect(fb); }
    }
  });
  return { questions: rows.length, url: form.getPublishedUrl(), editUrl: form.getEditUrl() };
}

// The folder holding the unit's other guide templates, so the Form sits next to them.
function unitFolder_(a) {
  const other = assignmentRows_().find(r => r.Course === a.course.code && r.Unit === a.unit && r.TemplateId &&
                                            (r.Mode || 'solo').toLowerCase() !== 'quiz');
  if (!other) return null;
  try { return (Drive.Files.get(other.TemplateId, { supportsAllDrives: true, fields: 'parents' }).parents || [])[0] || null; }
  catch (err) { return null; }
}

// Writes the Form's ID into the quiz row's TemplateId cell.
function setTemplateId_(a, id) {
  const tab = assignmentTabs_().find(t => t.course === a.course.code);
  const sheet = SpreadsheetApp.openById(settings_().REGISTRY_ID).getSheetByName(tab.tab);
  const vals = sheet.getDataRange().getValues();
  const head = vals[0].map(h => String(h).trim());
  const kc = head.indexOf('Key'), tc = head.indexOf('TemplateId');
  const r = vals.findIndex((row, i) => i > 0 && String(row[kc]).trim().toLowerCase() === a.key.toLowerCase());
  if (r === -1 || tc === -1) throw new Error('Couldn’t find ' + a.key + ' in the ' + tab.tab + ' tab.');
  sheet.getRange(r + 1, tc + 1).setValue(id);
  CacheService.getScriptCache().remove('tab_' + tab.tab);
}

// Where a student's Start Quiz click goes. Cached so a whole class clicking at once is quick.
function quizUrl_(a) {
  const cache = CacheService.getScriptCache();
  const hit = cache.get('qz_' + a.templateId);
  if (hit) return hit;
  const url = FormApp.openById(a.templateId).getPublishedUrl();
  cache.put('qz_' + a.templateId, url, CACHE_SECONDS);
  return url;
}

// Number of submissions, for the teacher page.
function quizResponses_(a) {
  if (!a.templateId) return 0;
  try { return FormApp.openById(a.templateId).getResponses().length; } catch (err) { return 0; }
}

// Grade now, for a quiz.
function gradeQuiz_(a) {
  if (!a.templateId) throw new Error('Build the quiz first.');
  const k = a.key.toLowerCase();
  const form = FormApp.openById(a.templateId);
  if (!a.open && form.isAcceptingResponses()) form.setAcceptingResponses(false);   // closed in the registry: close the Form too
  const names = rosterNames_(a.course);
  const sheet = gradesSheet_(a.course);
  const book = readGrades_(sheet);
  const now = new Date();
  const summary = { graded: 0, kept: 0, overridden: 0, excused: 0, notStarted: 0, waiting: 0, problems: [] };

  // Points possible, and which questions are short answer.
  let possible = 0;
  const shortIds = {};
  form.getItems().forEach(it => {
    const t = it.getType();
    if (t === FormApp.ItemType.MULTIPLE_CHOICE) possible += it.asMultipleChoiceItem().getPoints();
    else if (t === FormApp.ItemType.PARAGRAPH_TEXT) { possible += it.asParagraphTextItem().getPoints(); shortIds[it.getId()] = true; }
  });
  if (!possible) throw new Error('This Form has no point values. Click Build quiz again.');

  const latest = {};
  form.getResponses().forEach(resp => {
    const email = String(resp.getRespondentEmail() || '').toLowerCase();
    if (email && (!latest[email] || resp.getTimestamp() > latest[email].getTimestamp())) latest[email] = resp;
  });
  let toScore = 0;
  Object.keys(latest).forEach(email => {
    let earned = 0, unscored = 0;
    latest[email].getGradableItemResponses().forEach(ir => {
      const sc = Number(ir.getScore()) || 0;
      earned += sc;
      if (shortIds[ir.getItem().getId()] && !(sc > 0) && String(ir.getResponse() || '').trim()) unscored++;
    });
    const bk = k + '|' + email;
    const prev = book[bk] || {};
    const o = overrideOf_(prev);
    const n = names[email] || { last: email.split('@')[0], first: '' };
    let note = earned + ' of ' + possible + ' points';
    if (unscored) { note += ' · Short answers to score: ' + unscored; toScore++; }
    book[bk] = {
      assignment: k, last: n.last, first: n.first, email: email,
      percent: o ? o.percent : Math.round(100 * earned / possible), source: o ? o.source : 'Quiz',
      comment: prev.comment || '', missing: note, override: blank_(prev.override) ? '' : prev.override,
      firstGraded: prev.firstGraded || now, lastGraded: now, link: ''
    };
    if (o) summary[o.status]++; else summary.graded++;
  });

  // Once the quiz is closed, everyone in the class who never submitted gets 0 and "Not taken".
  if (!a.open) {
    Object.keys(names).forEach(email => {
      if (latest[email]) return;
      const bk = k + '|' + email;
      const prev = book[bk] || {};
      const o = overrideOf_(prev);
      book[bk] = {
        assignment: k, last: names[email].last, first: names[email].first, email: email,
        percent: o ? o.percent : 0, source: o ? o.source : 'Not taken', comment: prev.comment || '',
        missing: 'Not taken', override: blank_(prev.override) ? '' : prev.override,
        firstGraded: prev.firstGraded || now, lastGraded: now, link: ''
      };
      if (o) summary[o.status]++; else summary.notStarted++;
    });
  } else {
    summary.problems.push('The quiz is still open, so students who haven’t submitted aren’t marked yet. Uncheck Open, then click Grade now again.');
  }
  if (toScore) summary.problems.push(toScore + ' student' + (toScore === 1 ? ' has' : 's have') +
    ' short answers to score in the Form (Responses › Question). Score them, then click Grade now again.');
  writeGrades_(sheet, book);

  if (/^(yes|true|on)$/i.test(settings_().CLASSROOM_GRADES || '') && a.course.classroom.length) {
    try {
      const c = pushToClassroom_(a, book);
      summary.problems.push('Classroom: ' + c.posted + ' draft grade' + (c.posted === 1 ? '' : 's') + ' updated. Review and return them in Classroom.');
    } catch (err) { summary.problems.push('Classroom: ' + err.message); }
  }
  return summary;
}
