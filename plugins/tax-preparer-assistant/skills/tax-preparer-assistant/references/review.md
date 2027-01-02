# Reviewing a client ("check the Patels")

The review reads the client's folder and organizer, writes findings to the private
workpaper, and gives the client one clear list of what's needed. It does not prepare the
return, compute tax, or tell anyone they qualify for anything.

## 0. Before reading anything

- Roster Consent must be Signed and not expired. If not, stop, say so, and offer the
  consent reminder email.
- Find the folder from the roster's Folder type and link (`references/client-roster`). If it
  can't be reached, say which step failed and offer the "Folder not shared yet" email.
- Open or create the workpaper (`references/workpaper`).

## 1. Find the files (names only)

List the folder and its subfolders. Identify by name (`references/file-contract` section 1):
the organizer (`00 START HERE ...xlsx`, or `00 Organizer/`, or any `.xlsx` with a
`Screening` sheet), `00 For your preparer.txt`, `00 TO-DO from your preparer.xlsx`, and
the document files. Skip `00 For helpers.txt` (the client's guide for family members
helping them; not a tax document) and `00 Upload list for your preparer.txt` (the
client's list of what they uploaded to a portal and when; read it only to see which
files a portal upload should contain). Portal uploads usually arrive without subfolders:
identify those files by name. If the workpaper's File Moves sheet has Copied rows, the
documents were sorted into a copy in the Practice folder (`references/sort-files`): count
each document once, and list client files that aren't in the copy yet as new. A file may have been added by a client's helper
rather than the client; the organizer's Files Received sheet shows who, in `Added by`.

If there is no organizer, review documents only and add a client task: "Fill in the tax
organizer" (or offer to send one).

## 2. Read the organizer

Read by defined name and sheet name, never by cell address (`references/file-contract`
section 2):

- Every `Q_<id>` screening answer.
- Taxpayer Info: names, filing status, dates of birth (only to know ages 65+ or 70½;
  don't copy them anywhere), states.
- Document Checklist: Needed? and Have it? per document.
- Payments & Prior Year and Questions for Preparer (client's questions to you).
- Table totals `T_...` where a rule needs them.

Opening the organizer is fine: the client wrote it for the preparer. **Uploaded documents
are different**: never open them unless the roster says May open documents? = Yes, and
then only to identify the form type on the first page. Never copy amounts, SSNs or
account numbers from a document into any file.

## 3. Crosscheck documents

Take the needed documents and each one's subfolder from the organizer's Document
Checklist (`Needed?` = Needed; `Save in folder`), not from the organizer plugin's data
files, which don't hold state documents. Match files with the rules in
tax-intake-organizer-us document-folder reference (Step D) when that plugin is
available here. Otherwise match each Needed document to file names by its form number and
common words (W-2, 1099-INT, 1098, 1095-A ...). A consolidated or composite brokerage
1099 counts for 1099-INT, 1099-DIV and 1099-B and is in the right folder in either
Income or Investments. Record each document's status on the
workpaper's Documents sheet: Received, Missing, Wrong folder, Duplicate, Wrong year
(a year other than the tax year in the name), or Not needed. Unrecognised files are
listed, not opened. Wrong-folder and unrecognised files are the preparer's to sort
(step 7), not a task for the client.

## 4. Apply the review rules

For each rule in `structure/review-rules.json`, in file order:

- `when`: fires if any listed `Q_<id>` is Yes or Not sure.
- `condition`: evaluate from the organizer and workpaper; when it can't be judged from
  what's there, add it as a preparer task ("Check whether EITC could apply") instead of
  guessing. A rule whose condition is unconfirmed never sends its `client_question`
  until the preparer confirms it applies; asking a high-income client about EITC is
  noise.
- Skip `prior_year` rules if the workpaper's Prior Year sheet is empty; add a preparer
  task "Fill in last year's summary" for returning clients.
- Rules with `status: verify` carry "(verify)" in the workpaper and never in client
  wording.

Each fired rule becomes one row on the workpaper's Review sheet: Kind, Rule id, Area,
Finding, Why, Evidence needed, Status Open. Due diligence rules also add their block on
the Due Diligence sheet.

## 5. Decide what goes to the client

From Review rows and missing documents, build the client list:

- A missing needed document → a To-Do row ("Your 1099-DIV from <payer if the organizer
  names one>", where to put it). With more than 5 missing, make one row per subfolder
  instead ("Add these 6 documents to 05 Home & Property: ..."), so the list stays short.
- A rule with a non-empty `client_question` → a row on **Questions from Preparer** in the
  organizer, and a To-Do row pointing to it. Fill `{form}` / `{payer}` placeholders from
  the workpaper.
- Opportunities and flags without a `client_question` stay preparer-only.
- Deduplicate: one To-Do row per thing the client must do.

Show the preparer the proposed client list and the preparer-only findings, grouped:
Due diligence, Flags, Missing documents, Prior year, Opportunities. Let them drop or
reword items. Nothing is written to the client's folder before they approve.

## 6. Write (after approval)

1. **Workpaper**: Documents, Review, Due Diligence, Preparer Tasks, Client Tasks (with
   First asked = today), Summary.
2. **Organizer**: add or replace the `Questions from Preparer` sheet only, columns as in
   `references/file-contract`. Keep existing rows and the client's answers; append new
   questions; mark rows whose issue is resolved as Done. Optionally add a cell comment
   starting `Preparer:` on a specific organizer cell the question is about. Never change
   any other cell. The client, their helpers or a colleague may have it open: check for
   a newer copy just before saving and redo the change on it; if a local copy is open in
   Excel (an Excel lock file next to it), write nothing until it's closed (`references/team`, section 5).
   If your tools can't replace the file's contents, give the preparer the updated
   organizer and the steps there; never add a second organizer to the client's folder.
3. **TO-DO file**: write `00 TO-DO from your preparer.xlsx` in the folder root per
   `references/file-contract` section 3. Re-read it just before writing, so rows the client
   marked Sent a moment ago are kept; replace the rest with the current list. Keep a
   "We sorted your files" row too. Set `TODO_open_count`. Create the file only the first
   time; after that, update that same file (`references/team`, section 5).
4. **Roster**: Last folder check, Docs received ("14 of 17"), Open client items, Open
   preparer items, Flags, Stage (Ready to prep when nothing is open for the client and no
   due diligence is open; otherwise Collecting docs or Waiting on client), Next action,
   Next due. In team mode, add a Change Log row; if the client has no Assigned to yet,
   ask whether to assign them to the person working.

Without write access to the client folder, write the workpaper and roster only, and put
the client list in the nudge email draft instead (still no amounts or SSNs).

## 7. Report

One short message: documents received, top 3 client items, flags count, due diligence
open, and the next step. Offer to draft the nudge email
(`templates/follow-up-emails`).

If any files are loose in the root, in `09 Unsorted`, in the wrong folder or unrecognised,
add one line: "<n> files are out of place. Want me to sort them?" On a yes, follow
`references/sort-files`. If they say no, don't offer again for the same files.

## When the client answers

"Check the Patels again" repeats steps 1 to 7. Answered questions (Your answer filled)
are shown to the preparer to accept; accepted ones become Done in both files, and the
Review row becomes Resolved or stays Open with the preparer's note.
