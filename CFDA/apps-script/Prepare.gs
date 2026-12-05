// Prepare.gs — the "Prepare copies" button on the teacher page (<web app URL>?admin).
// Add this as a new file in the CFDA Assignments Apps Script project.
//
// Makes every rostered student's copy of a solo lesson before class. Students still open their
// guide from the class website. When they click Start, the script only has to find the copy,
// which takes a second or two. Nothing is posted to Google Classroom; Grade now still does that.
//
// Only you can run it. The isOwner_ check below runs on Google's server, so it still blocks a
// student who finds the function name and calls it from their browser's developer console.
// Hiding the button alone would not do that.
//
// Safe to click more than once: students who already have a copy are skipped, so a second
// click only fills in whoever is missing (new students, or anyone a timeout or Google error missed).

const PREPARE_TIME_LIMIT = 4.5 * 60 * 1000;   // stop before Google's 6-minute limit
const PREPARED_CACHE_SECONDS = 21600;         // 6 hours, the longest the cache allows

// Called from Admin.html.
function prepareCopies(key) {
  if (!isOwner_(Session.getActiveUser().getEmail().toLowerCase())) throw new Error('Teachers only.');
  const a = getAssignment_(String(key || '').trim().toLowerCase());
  if (!a) throw new Error('No assignment called ' + key + '.');
  if (a.mode === 'group') {
    throw new Error('Group guides can’t be prepared ahead, because students choose their teammates when they open them.');
  }

  const started = Date.now();
  const roster = syncRoster_();                 // the class list from Google Classroom
  const has = {};                               // one Drive search for the whole class
  listCopiesWithMembers_(a.key).forEach(function (f) {
    f.members.forEach(function (m) { has[m] = true; });
  });

  const cache = CacheService.getScriptCache();
  const result = { made: 0, already: 0, left: 0, problems: [] };
  roster.forEach(function (s) {
    if (has[s.email]) { result.already++; return; }
    if (Date.now() - started > PREPARE_TIME_LIMIT) { result.left++; return; }

    // The same marks doGet uses, so a student clicking right now and this button never
    // make two copies for the same student.
    const tag = a.key + '_' + userTag_(s.email);
    if (cache.get('cp_' + tag) || cache.get('mk_' + tag)) { result.already++; return; }
    cache.put('mk_' + tag, '1', 60);
    try {
      const file = makeCopy_(a, [s.email]);     // same name, folder, sharing and log as a student click
      cache.put('cp_' + tag, JSON.stringify(file), PREPARED_CACHE_SECONDS);
      result.made++;
    } catch (err) {
      cache.remove('mk_' + tag);
      result.problems.push(s.first + ' ' + s.last + ': ' + err.message);
    }
  });

  if (result.problems.length) {
    result.problems.push('Those students can still click Start in class, or click Prepare copies again.');
  }
  if (result.left) {
    result.problems.push('Ran out of time with ' + result.left + ' student' + (result.left === 1 ? '' : 's') +
                         ' left. Click Prepare copies again to finish.');
  }
  return result;
}
