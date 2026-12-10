// ===== Start a lesson over =====
// Run from the Apps Script editor (pick the function, click Run). Not part of the website.
//
// Sets every student's copy of one lesson aside so the next click on the lesson button makes a
// fresh copy from the current master. Nothing is deleted: each old copy is renamed "OLD - …",
// moved to a "<lesson folder> - OLD copies" folder next to the lesson folder, and loses its copy
// labels, so the website, Prepare copies and grading no longer see it. Students keep edit access.

function startOverG8Lesson2() {
  startOverLesson_('g8-u1-l2');
}

function startOverLesson_(key) {
  const a = assignment_(key);
  if (!a) throw new Error('No assignment called ' + key);
  const lessonFolder = lessonFolder_(a);
  const parent = Drive.Files.get(lessonFolder, { supportsAllDrives: true, fields: 'name,parents' });
  const oldFolder = folder_(parent.parents[0], parent.name + ' - OLD copies');

  const options = driveQuery_("appProperties has { key='csKey' and value=" + driveString_(a.key.toLowerCase()) +
                              " } and trashed = false");
  options.fields = 'nextPageToken,files(id,name,parents,appProperties)';
  options.pageSize = 1000;
  const files = [];
  do {
    const res = Drive.Files.list(options);
    files.push.apply(files, res.files || []);
    options.pageToken = res.nextPageToken;
  } while (options.pageToken);

  const cache = CacheService.getScriptCache();
  let moved = 0;
  files.forEach(f => {
    const p = f.appProperties || {};
    if (p.csTerm && p.csTerm !== a.course.term) return;           // only this term's copies
    if (p.csCopyKey) cache.remove('cp_' + p.csCopyKey);          // forget the "recently opened" shortcut
    Drive.Files.update({
      name: /^OLD - /.test(f.name) ? f.name : 'OLD - ' + f.name,
      appProperties: { csCopyKey: null, csKey: null, csOldKey: a.key.toLowerCase() }
    }, f.id, null, {
      supportsAllDrives: true,
      addParents: oldFolder,
      removeParents: (f.parents || []).join(',')
    });
    moved++;
  });
  Logger.log('Set aside ' + moved + ' copies of ' + a.key + ' in "' + parent.name + ' - OLD copies".');
}
