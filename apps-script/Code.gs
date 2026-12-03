// One deployment serves every grade. Keep roster and registry data in a private Sheet.
const FOLDER_TYPE = "application/vnd.google-apps.folder";

function doGet(event) {
  try {
    const settings = PropertiesService.getScriptProperties().getProperties();
    const email = Session.getActiveUser().getEmail().trim().toLowerCase();
    if (!email || email.split("@")[1] !== settings.SCHOOL_DOMAIN) {
      return page_("Use your school account", "Sign in with your school Google account and open the guide again.");
    }
    const key = String(event?.parameter?.a || "").trim().toLowerCase();
    if (!/^[a-z0-9-]{1,64}$/.test(key)) {
      return page_("Missing activity guide", "Go back to the lesson and use Open my activity guide.");
    }
    const registry = SpreadsheetApp.openById(settings.REGISTRY_ID);
    const assignment = rows_(registry, "Assignments").find(row => row.Key === key);
    if (!assignment) return page_("Guide unavailable", "Ask your teacher for the activity guide.");

    const semester = assignment.Grade === "8" ? settings.GRADE_8_SEMESTER : "";
    if (assignment.Grade === "8" && !/^[12]$/.test(semester)) {
      throw new Error("Set GRADE_8_SEMESTER to 1 or 2.");
    }
    const property = semester
      ? "CLASSROOM_GRADE_8_SEMESTER_" + semester
      : "CLASSROOM_GRADE_" + assignment.Grade;
    const courseIds = (settings[property] || "").split(",").map(id => id.trim()).filter(Boolean);
    const student = courseIds.length
      ? classroomStudent_(courseIds, email)
      : rows_(registry, "Roster").find(row =>
        row.Email.toLowerCase() === email && row.Grade === assignment.Grade &&
        (!semester || row.Semester === semester));
    if (!student?.Name) {
      return page_("Guide unavailable", "Ask your teacher to check your class roster.");
    }
    const term = settings.TERM;
    const grade = assignment.Grade;
    if (!term || !/^[6-8]$/.test(grade) || !assignment.Unit || !assignment.Title ||
        !assignment.TemplateId || !settings.STUDENT_WORK_FOLDER_ID) {
      throw new Error("Incomplete term, assignment, or folder settings.");
    }

    const lock = LockService.getScriptLock();
    if (!lock.tryLock(25000)) {
      return page_("Guide is busy", "Wait a few seconds, then open the guide again.");
    }
    try {
      const file = openCopy_(registry, settings, assignment, student, email, semester);
      if (!file) return page_("Guide is closed", "Your teacher will let you know when you can start.");
      return page_("Your activity guide", "Use the same lesson button any time to return to your work.", file.webViewLink);
    } finally {
      lock.releaseLock();
    }
  } catch (error) {
    console.error(error.message);
    return page_("Couldn’t open the guide", "Try again in a moment. If it still won’t open, ask your teacher.");
  }
}

function classroomStudent_(courseIds, email) {
  for (const courseId of courseIds) {
    let pageToken;
    do {
      const page = Classroom.Courses.Students.list(courseId, {
        pageSize: 100,
        pageToken,
        fields: "nextPageToken,students(profile(emailAddress,name(fullName)))"
      });
      const match = page.students?.find(student => student.profile?.emailAddress?.toLowerCase() === email);
      if (match) return { Name: match.profile.name?.fullName?.trim() };
      pageToken = page.nextPageToken;
    } while (pageToken);
  }
  return null;
}

// Run this from the Apps Script editor to find the IDs of your active classes.
function listMyClassroomCourses() {
  let pageToken;
  do {
    const page = Classroom.Courses.list({
      teacherId: "me", courseStates: ["ACTIVE"], pageSize: 100, pageToken
    });
    for (const course of page.courses || []) {
      console.log([course.id, course.name, course.section].filter(Boolean).join(" | "));
    }
    pageToken = page.nextPageToken;
  } while (pageToken);
}

function openCopy_(registry, settings, assignment, student, email, semester) {
  const recordTerm = semester ? settings.TERM + " / Semester " + semester : settings.TERM;
  const sheet = registry.getSheetByName("Copies");
  const entry = rows_(registry, "Copies").find(row =>
    row.Term === recordTerm && row.Key === assignment.Key && row.Email === email);
  let file;
  if (entry) {
    // An inaccessible recorded copy needs teacher attention. Never silently replace it.
    file = Drive.Files.get(entry.FileId, { supportsAllDrives: true, fields: "id,webViewLink,trashed" });
    if (file.trashed) throw new Error("Recorded guide is in Trash.");
  } else {
    if (assignment.Open.toUpperCase() !== "TRUE") return null;
    const term = folder_(settings.STUDENT_WORK_FOLDER_ID, settings.TERM);
    const grade = folder_(term, "Grade " + assignment.Grade);
    const cohort = semester ? folder_(grade, "Semester " + semester) : grade;
    const unit = folder_(cohort, "Unit " + assignment.Unit);
    const lesson = assignment.Lesson || assignment.Key.match(/-l([1-9][0-9]*)$/)?.[1];
    const topic = lesson ? "Lesson " + lesson + " - " + assignment.Title : assignment.Title;
    const guideTitle = lesson ? "U" + assignment.Unit + "L" + lesson + " " + assignment.Title : assignment.Title;
    const destination = folder_(unit, topic);
    const copyKey = Utilities.base64EncodeWebSafe(Utilities.computeDigest(
      Utilities.DigestAlgorithm.SHA_256, JSON.stringify([recordTerm, assignment.Key, email])
    ));
    const existing = findInFolder_(destination,
      "appProperties has { key='csCopyKey' and value=" + driveString_(copyKey) + " }");
    file = existing || Drive.Files.copy({
      name: student.Name + " - " + guideTitle,
      parents: [destination],
      appProperties: { csCopyKey: copyKey }
    }, assignment.TemplateId, { supportsAllDrives: true, fields: "id,webViewLink" });
    // Record the file before sharing so a sharing error can be retried on the same copy.
    sheet.appendRow([recordTerm, assignment.Key, email, file.id]);
    SpreadsheetApp.flush();
  }

  const teacher = settings.TEACHER_EMAIL?.trim().toLowerCase();
  if (teacher && teacher !== Session.getEffectiveUser().getEmail().toLowerCase()) {
    ensureEditor_(file.id, teacher);
  }
  ensureEditor_(file.id, email);
  return file;
}

function rows_(book, name) {
  const sheet = book.getSheetByName(name);
  if (!sheet) throw new Error("Missing sheet: " + name);
  const [headers, ...values] = sheet.getDataRange().getDisplayValues();
  return values.filter(row => row[0].trim()).map(row =>
    Object.fromEntries(headers.map((header, index) => [header.trim(), row[index].trim()])));
}

function folder_(parent, name) {
  const existing = findInFolder_(parent, "mimeType = '" + FOLDER_TYPE + "' and name = " + driveString_(name));
  if (existing) return existing.id;
  return Drive.Files.create({ name, mimeType: FOLDER_TYPE, parents: [parent] }, null,
    { supportsAllDrives: true, fields: "id" }).id;
}

function findInFolder_(parent, condition) {
  const folder = Drive.Files.get(parent, { supportsAllDrives: true, fields: "driveId" });
  const options = {
    q: driveString_(parent) + " in parents and trashed = false and " + condition,
    fields: "nextPageToken,files(id,webViewLink)",
    supportsAllDrives: true,
    includeItemsFromAllDrives: true,
    corpora: folder.driveId ? "drive" : "user"
  };
  if (folder.driveId) options.driveId = folder.driveId;
  do {
    const result = Drive.Files.list(options);
    if (result.files?.length) return result.files[0];
    options.pageToken = result.nextPageToken;
  } while (options.pageToken);
  return null;
}

function ensureEditor_(id, email) {
  const options = { supportsAllDrives: true, fields: "nextPageToken,permissions(id,emailAddress,role,deleted)" };
  do {
    const result = Drive.Permissions.list(id, options);
    const match = result.permissions?.find(permission =>
      !permission.deleted && permission.emailAddress?.toLowerCase() === email);
    if (match) {
      if (!["owner", "organizer", "fileOrganizer", "writer"].includes(match.role)) {
        Drive.Permissions.update({ role: "writer" }, id, match.id, { supportsAllDrives: true });
      }
      return;
    }
    options.pageToken = result.nextPageToken;
  } while (options.pageToken);
  Drive.Permissions.create({ type: "user", role: "writer", emailAddress: email }, id,
    { supportsAllDrives: true, sendNotificationEmail: false });
}

function page_(title, message, url) {
  const link = url && /^https:\/\/docs\.google\.com\//.test(url)
    ? '<p><a target="_top" href="' + url.replace(/&/g, "&amp;").replace(/"/g, "&quot;") + '">Open your Google Doc</a></p>'
    : "";
  return HtmlService.createHtmlOutput(
    '<main style="max-width:40rem;margin:4rem auto;padding:1rem;font:18px system-ui">' +
    "<h1>" + title + "</h1><p>" + message + "</p>" + link + "</main>"
  ).setTitle(title).addMetaTag("viewport", "width=device-width, initial-scale=1");
}

function driveString_(value) {
  return "'" + String(value).replace(/\\/g, "\\\\").replace(/'/g, "\\'") + "'";
}
