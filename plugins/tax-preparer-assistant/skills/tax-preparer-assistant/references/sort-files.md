# Sorting a client's files ("sort the Patels' files", "undo the Patels' sort")

Optional. A client sends everything loose, in the wrong subfolders, or as `scan001.pdf`.
Sorting puts each document in the numbered subfolder it belongs in and can give it a
clearer name. The preparer approves every move first, nothing is ever deleted or
replaced, and every move is recorded so it can be undone.

Run it only when the preparer asks, or says yes to the offer at the end of a review.

Data: `structure/sort-files.json` (word lists, the File Moves record), and the document
keywords, folders and naming in `structure/email-intake.json`.

## 0. Before anything

- **Consent.** Roster Consent must be Signed and not expired, as for a review. If not,
  stop and offer the consent reminder email.
- **Names only.** Work from file names, folders, sizes and who added each file. Open a
  document only as step 3 allows.
- **Workpaper.** Open or create it (`references/workpaper`). If it has no `File Moves`
  sheet yet, add it (columns in `sort-files.json`). It is the undo record and stays in
  the Practice folder.

## 1. Where to sort

Choose one place for the whole client and say which:

- **The client's own folder**, when the preparer can move files in it. There is then only
  one set of files.
- **A sorted copy**, when they can't (view-only access, or the storage refuses): copy
  into `Clients/<Client ID> <Household>/Sorted Tax-<year>/` in the Practice folder, and
  leave the client's files alone.
- **Zip file**: sort the unpacked copy in `Clients/<id>/Tax-<year>/`. The original zip
  stays as it is.
- **Portal files** the preparer saved to their computer: make the sorted copy, and leave
  the saved files where they are.

Check before showing any list, so the list is true:

- **Google Drive.** Edit access is not enough: the connector often may not move files
  that the client added. Read each file's own capabilities: `canMoveItemWithinDrive` for
  a move, `canEdit` for a rename. If any file to be moved can't be, don't sort half the
  folder. Say so, and offer: sort the folder through Google Drive's synced copy on this
  computer, if there is one (local file access moves everything); a list of moves to
  make by hand; or a sorted copy. Recommend the synced copy when it is available,
  otherwise the sorted copy.
- **OneDrive.** A move works only inside the same drive, and needs edit access.
- **Local or synced folder** (Dropbox, Box, iCloud Drive too): needs write access. Skip a
  file that is open or locked and say so.

## 2. List and recognise

List every file with its folder, name, size, link or id, and who added it. Leave out,
and never move:

- anything in the root whose name starts with `00`, and an old `00 Organizer` subfolder;
- the organizer workbook, whatever its name; Excel lock files; names starting with a dot;
- files the preparer or a colleague added themselves, such as a draft return or signed
  forms. Files that email intake filed (the `Email Intake` log lists them) can be moved.

Recognise each remaining file by the `_about` rules of `email-intake.json`. Its folder is
the organizer's Document Checklist `Save in folder` for that document, when there is one;
otherwise the `folder` in `email-intake.json`. Match subfolders by their leading number.

Then decide for each file:

- **Already right**: in the correct subfolder, or deeper inside it. A consolidated 1099 is
  right in Income or Investments. Leave it.
- **Move**: recognised and somewhere else (the root, `09 Unsorted`, a wrong subfolder).
- **Ask**: the name is unclear (step 3).
- **Possible duplicate**: same document and same size as another file once copy marks
  such as ` (1)` or ` - Copy` are removed. Leave the extra copy where it is and list it;
  the preparer or client can delete it.
- **Different year**: the name has only years other than the tax year and the year after.
  Last year's return and tax letters go in `01 Personal & Prior Year` as usual. List
  anything else and leave it.

A folder the client made (`Oak Street rental`, `Dad`) may be a grouping on purpose. Ask
once per folder: sort its files, move the folder whole, or leave it. When its files are
sorted, the empty folder stays; never delete it.

## 3. Ask about unclear names

Never guess. A file is unclear when:

- **What is it?** Nothing matches (`scan001`, `IMG_2041`); or the only match is one of the
  `vague_words` and the file isn't already in that document's folder; or it names two
  different documents (`W-2 and 1099-INT`): one form, or several scanned together?
- **Who is it from?** The name is only the form (`W-2.pdf`) and there is another of the
  same form, or the organizer or the Prior Year sheet lists several payers for it.
- **Which version?** It has a `maybe_corrected` word (`v2`, `updated`); or two files have
  the same name without copy marks and version words but different sizes. A `corrected`
  word is clear: don't ask, unless it could replace more than one file.

Look first for an earlier answer in the File Moves notes, the Email Intake log and the
organizer's Files Received notes, and don't ask again. Then ask the preparer, at most
five files a round (a run like `IMG_2041` to `IMG_2046` together), files in the root and
`09 Unsorted` first, with tap-to-select where the app has it:

1. "What is `scan001.pdf`?" Offer two or three documents still missing from the checklist,
   then "Something else" and "I don't know".
2. "Who sent it?", and on a joint return "Whose is it?"
3. "Is it the original, a corrected version, another copy, or a separate form?" Ask this
   too when answer 1 is a form someone sends (W-2, 1099, 1098, K-1, T4, T5). For
   corrected, ask which file it replaces.

Their answer beats the file name. On **"I don't know"**:

- If the roster says May open documents? = Yes, offer to open the first page, only to read
  the form type, the issuer, whose it is and whether it is marked corrected. Copy no
  amounts or numbers.
- Otherwise offer to ask the client. This adds a To-Do row in step 6 ("Tell us what
  `scan001.pdf` is"), and a row on Questions from Preparer when there is an organizer.
- Either way, a file nobody can name stays where it is.

One file holding several forms goes in the folder of the first; note the others in the
record and on the workpaper's Documents sheet.

## 4. Show one list and get approval

Say where you are sorting (step 1), then list, one line per file:

Example:

- **Patel (C001)**, 9 files, sorting in the client's shared folder
- Moves (3):
  - `W-2 Acme Ravi.pdf`: top of the folder → 02 Income
  - `1098 Wells Fargo.pdf`: 09 Unsorted → 05 Home & Property
  - `scan001.pdf`: 09 Unsorted → 02 Income (you said: 1099-INT, Chase)
- Clearer names, optional (2):
  - `W-2 Acme Ravi.pdf` → `W-2 - Acme - Ravi.pdf`
  - `scan001.pdf` → `1099-INT - Chase.pdf`
- Staying put: 3 already right, 1 possible duplicate, 1 to ask the client about

Moves and names are **two separate choices**: "Move these 3 files?" and "Also use the
clearer names?" Yes to the moves alone keeps every name as it is. The preparer can change
or drop any line. Change nothing until they approve. If they say no, record nothing.

**Names** follow `naming` in `email-intake.json`: the form, sender and person, with
` - corrected` for a corrected form. Suggest one only when it is clearer than what is
there, and keep the file's extension. A name that holds something like an SSN, SIN or
account number (`forbidden_patterns`) is always worth suggesting; don't repeat the
number: show it as `###` in the list and in the record.

**Name already taken** in the new folder: never overwrite. Add ` - 2` (` - corrected 2`
for a corrected form) and show that in the list, as part of the move.

## 5. Move

1. **List again** and compare with step 2. Drop any file that has gone, moved or changed
   size since, and say so.
2. **Write the record first.** Add one File Moves row per file with Status = Planned and
   the same Batch number (the last one plus 1), and save the workpaper as in
   `references/team`, section 5. If your tools can't replace its contents (a Google Drive
   connector that only creates files), give the preparer the updated workpaper and the
   upload steps there, and wait until the live file shows the Planned rows. The results
   then go in the one updated workpaper you give at the end. No record, no moves.
3. **Make the subfolders** that will get a file and don't exist yet, named as in `folders`
   of `email-intake.json`.
4. **Move, or copy, one file at a time:**
   - Google Drive: `update_file` with the new folder as `parentId`, and `title` only for
     an approved name. For a sorted copy, `copy_file` with the folder and the name.
   - OneDrive: `sharepoint_move_item`, with `newName` only for an approved name. For a
     sorted copy, `sharepoint_copy_item`.
   - Local or synced folder: move, or copy for a sorted copy. Check first that nothing
     has that name.
5. **Check and record.** List the folders again, then set each row to Done or Failed. If
   a move fails, leave that file, carry on with the rest and report it. If several fail
   in a row, stop. Report as done only what the new listing shows.

Never delete a file or folder, never replace a file, and never move anything out of the
client's `Tax-<year>` folder.

## 6. Afterwards

- **Workpaper**: update File name, Folder and Status on the Documents sheet. A corrected
  form and the one it replaces both stay; note which one it replaces.
- **Email Intake log**: update Saved as, Folder and Link for any file it lists.
- **Client's TO-DO file** (`references/file-contract`, section 3), after the same approval,
  when files moved in the client's own folder. Show these rows with the list in step 4:
  - One row with Status `Done`, so it doesn't count as open: "We sorted your files: 3
    moved into the numbered folders" (add "and 2 renamed"); Why "So each document is easy
    to find. Nothing was deleted and you don't need to do anything."; Where to put it: blank. Replace an earlier
    row of this kind instead of adding another.
  - One Open row for each file the client is asked about, with "09 Unsorted" or "Answer
    on the Questions from Preparer sheet" under Where to put it.
- For a sorted copy the client's files haven't moved, so leave out the first row. Without
  write access, put the questions in the nudge email draft, without file names that show
  a payer or a number.
- **Roster**: the usual update, and in team mode one Change Log row ("Sorted 3 files in
  the client's folder").

Report in a few lines: how many moved, renamed, left alone, failed, and what the client
will be asked; then "Say 'undo the Patels' sort' to put everything back."

**Keeping a sorted copy current.** The File Moves record shows which client files were
copied. On the next review or sort, compare it with the client's folder by link or path
and size: offer to add new files and changed ones (a changed file is added next to the old
one, never over it). The client's folder stays the original.

## 7. Undo

"Undo the Patels' sort" reverses the latest batch, or the one they name; a single file
works too.

1. Take that batch's Done rows, last one first. For each, check that the file is still at
   its new place, by id or by name and size. One that was moved, renamed or changed since is
   left alone and listed.
2. Show the list, including names that go back, and get a yes.
3. Put each file back in its original folder under its original name. If that name is
   taken, or the folder is gone, ask. Never overwrite.
4. Check the listing, set the rows to Undone with the date in Note, and update the
   Documents sheet, the Email Intake log and the client's TO-DO row ("Your files are back
   where you had them"). New subfolders stay, even if empty.

Moves out of an original name that held a number are recorded with `###`, so that name
can't be restored: say so, and put the file back under its clearer name.

A sorted copy has nothing to undo: the client's files never moved. If the preparer doesn't
want the copy, they can delete that folder themselves.
