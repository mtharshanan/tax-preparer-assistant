# Working as a team ("set up my team", "show my clients")

For a small firm where more than one person works on clients: an owner, preparers,
helpers who chase documents, and someone who reviews returns before they go out.

**A solo preparer never needs this file.** Nothing here runs, asks a question or adds a
column until someone says "set up my team" (or "add Priya to the team"). Until then the
roster, workpapers and emails stay exactly as in the rest of the plugin. The one rule
that always applies, team or not, is safe saving (section 5): it adds no setup and is
only noticed when two people save the same file.

## 1. Turning team mode on

"Set up my team" (or adding the first colleague). Ask, in one message:

1. Each person's name, initials, work email and role (table below). The person running
   the setup is added first, as Owner unless they say otherwise.
2. **The address clients share their folders with.** Recommend one firm address that
   every preparer can use (a shared mailbox or group, such as the firm's tax address), so a
   client's folder reaches whoever is assigned, and nothing changes for the client when
   work moves between people. Without one, clients share with their assigned preparer.
3. **Second-person review before returns go out?** No (default), Yes for every client,
   or Per client.
4. The reply-to address and signature clients see. The client deals with one firm:
   invites, nudges and TO-DO files come from the firm, and the assigned preparer's name
   may appear in the signature.

Then, after the owner's yes on the list of changes:

- Add the **Staff** sheet, the team columns at the end of the Clients sheet, the team
  rows on Settings, the **Change Log** sheet and the team block on the Dashboard
  (`structure/roster.json`, entries marked `team`). Append columns after the last
  existing one so no formula or filter shifts. Fill Assigned to with the owner's
  initials for existing clients only if the owner says so; otherwise leave it blank,
  which shows up as "Unassigned".
- Set Settings `Team mode` = On.
- **Share the Practice folder** with each new staff email as editor, after the owner
  confirms the list. Share the `Tax Practice <year>` folder only, never a parent folder,
  and never with "anyone with the link". Clients never get access to it. On Dropbox,
  Box or iCloud Drive, give the owner the service's share steps (`references/email-intake`
  section 6) instead; each colleague then uses their own synced copy.
- Add the staff to the WISP outline's "who has access" line if the firm keeps one.

### Roles

| Role | Can do |
|---|---|
| Owner | Everything, including Settings, adding and removing staff, and reassigning anyone's clients |
| Preparer | Everything for clients assigned to them; assign unassigned clients to themselves; send to review |
| Reviewer | Everything a Preparer can, plus approve or send back returns prepared by someone else |
| Assistant | Invites, email intake, folder checks and nudges; no stage moves past Ready to prep |

Roles guide what Claude offers; they are not file permissions. Everyone on the Staff
list can open the whole roster and every client's workpaper, because they share the
Practice folder. A firm that must wall clients off from some staff keeps a separate
Practice folder for them.

## 2. Who is working

Claude needs to know who it is working for, to fill "my clients" and the log.

- At the first team command in a conversation, match the signed-in mailbox (Gmail or
  Outlook profile address) to a Staff email. If it matches one active person, use them
  and say so once ("Working as Priya").
- Otherwise ask once: "Which team member are you?" with the Staff names. Never guess
  from a name in a file.
- "I'm Sam today" switches for the rest of the conversation.

## 3. Assigning clients

- **"Assign the Patels to Priya"**: set Assigned to = Priya's initials. Log it.
- **"Assign all unassigned new clients to Priya"**, **"Move Priya's clients to Sam"**:
  list them first, one approval for the batch, one log line per client.
- **"Sam reviews the Patels"**: set Reviewer.
- **Adding a client** in team mode also asks who it's assigned to (default: the person
  adding it). Invites, nudges and email intake for that client stay the same.

When a client is reassigned, check the new person can reach the client's folder:

- Shared with the firm address: nothing to do.
- Shared with the previous preparer only: say so. Offer to draft a short email asking
  the client to also share with the firm address or the new preparer (the "Folder not
  shared yet" template, with `{share_email}`). Share it onward from the firm's side
  only if the person confirms the engagement letter lets firm staff see client files,
  the storage allows it, and they say yes to the exact address.
- A folder the firm made (Made by preparer): share it with the new person after a yes.

## 4. "Show my clients" and other views

- **"Show my clients"** / **"what's on my plate"**: clients whose Assigned to is me and
  whose Stage isn't Post-filing, overdue first, then by Next due, one line each: stage,
  waiting on, next action, due.
- **"What's waiting for my review?"**: clients in In review whose Reviewer is me (or
  blank, for Reviewers and the Owner).
- **"Who's stuck?"**, **"check all clients"**, **"check email for all clients"**: as
  for a solo preparer, over the whole firm, with the assignee's initials on each line.
  "Check my clients' email" limits it to my clients plus the unknown-sender search.
- **"Unassigned clients"**: clients with Assigned to blank.
- **"Team dashboard"**: the Dashboard's team block (open clients, overdue, waiting for
  review, per person).
- **"What changed today?"** / **"who changed the Patels?"**: read the Change Log,
  newest first.

## 5. Safe saves (always on, team or solo)

The roster, a workpaper, the client's organizer and the TO-DO file can each be open in
more than one place: a colleague, the client, or a client's helper. Each is one live
`.xlsx`. A save replaces the contents of that same file, so its link, sharing and history
stay. Never convert one to a Google Sheet. **Creating a file is never an update:** never
save a second copy and delete, trash or rename the first.

Before writing any of them:

1. **Find the live file** by its exact name. If there are several (a converted Google
   Sheet, a "(1)" copy), list them with their modified times and ask which is live.
2. **Check your tools.** Can one replace the contents of an existing file? Go by what it
   says it does: one that only creates files, or only changes a file's name or details,
   can't.
3. **If you can** (OneDrive, a local or synced folder, or another tool that replaces
   contents): note the file's id or path and its version marker, or its modified time if
   the tool gives no marker (and who modified it, when the storage shows it). Change only
   what this command touches, then recalculate. Write to the same id or path, passing the
   marker; without one, read the modified time again just before saving. If it changed,
   open the newer copy, redo only your change on it (the cells for this client, the rows
   you were adding), then save. Never save over a newer version and never write back the
   whole older copy. Confirm it is the same file, still `.xlsx`, with no extra copy. A
   modified time leaves a gap of a few seconds, so where the storage lists versions, check
   that nobody saved one in between; if someone did, say so and add their entries back.
4. **If you can't** (a Google Drive connector that only creates files): write nothing and
   say so. For about 10 cells or fewer, list the changes by sheet and row. For more, ask
   whether anyone saved the file since you read it, then give the updated file with the
   same name. Google Drive: right-click the `.xlsx` > File information > Manage versions >
   Upload new version. Don't drag it into the folder as a new file; that can make a second
   copy. Keep the roster's changes together and give one updated roster at the end of the
   session, not after each command. Say what is still to be uploaded, and never report it
   as saved.
5. **Nothing lost.** Saving with openpyxl clears the saved result of every formula, so
   recalculate, and save the result in the same folder as its input (LibreOffice rewrites
   relative file links otherwise). Formulas, defined names, dropdowns, conditional
   formatting, links, client answers and comments must all still be there.

Also:

- **Local or synced folder**: an Excel lock file next to the workbook (same name with a
  tilde and dollar sign in front, which Excel makes while the file is open) means it is
  open in Excel. Ask the person to close it, or to check with whoever has it open, before
  writing. Write nothing to it until then.
- If the newer copy came from someone else and the storage shows who, say so in one line
  ("Priya updated the roster a minute ago; I added my change to her version").
- Keep each write small: open, change, save, rather than holding a file through a long
  review. Write the workpaper first and the roster last, so a roster row never claims
  work the workpaper doesn't have.

For the client's organizer this replaces "if the organizer is open or locked, write
nothing": for a cloud organizer, use the newer copy; for a local one, wait for the Excel
lock file to go.

## 6. Change Log (team mode)

Every write Claude makes for a team member adds one row to the roster's Change Log
sheet, in the same save as the roster update: Date and time, Who (initials), Client ID,
File (Roster, Workpaper, Organizer, TO-DO, Client folder, Practice folder), What changed
(one plain line such as "Stage In prep → In review", "Filed 3 emailed documents",
"Assigned to PS"). Never an SSN, SIN, account number, amount or document content.

The log covers what Claude writes. Edits people type straight into a file show in the
storage's version history, not here. Newest rows go at the bottom; keep the sheet as a
table with a filter. It is part of the roster, so it is as private as the roster.

## 7. Review by a second person (optional)

Settings `Second-person review` = Yes (every client), Per client (only clients with
Review needed = Yes), or No. Off for a solo preparer. When it applies to a client:

**Stages.** In prep → **In review** → Client review. Changes requested moves the client
back to In prep; the stage list allows In review ↔ In prep.

**Send to review** ("send the Patels to review", by the preparer):

1. Run a **ready-for-review check** from the workpaper and organizer, and show it: open
   Review rows (flags, due diligence, prior year), Due Diligence blocks missing an
   answer or initials, open client items, missing documents, and organizer questions
   the client left unanswered. Items still open don't block sending, but the preparer
   sees them first and can add a note for the reviewer.
2. After a yes: Stage = In review, Waiting on = Reviewer, Review status = Ready for
   review, Prepared by = my initials, Next action = "Review return", Next due = per
   Settings `review_days` (default 2 business days). If Reviewer is blank, ask who
   (Reviewers and the Owner, never the preparer).
3. Offer a short internal email to the reviewer (draft only; no client details beyond
   household name and Client ID).

**Review** ("review notes for the Patels: ...", "approve the Patels", "send the Patels
back"), by the reviewer:

- The reviewer works in their tax software; Claude keeps the record. Notes go on the
  workpaper's **Firm Review** sheet (`structure/workpaper.json`), one row each: area,
  note, Raised by, Raised on, Status Open.
- **Send back**: Review status = Changes requested, Stage = In prep, Waiting on =
  Preparer, Next action = "Answer review notes (<n>)". The preparer answers each note in
  Preparer response and marks it Fixed or Accepted as is, then sends it to review again.
- **Approve**: only when every Firm Review note is Fixed or Accepted as is, and only by
  someone other than Prepared by. Review status = Approved, Reviewed by = my initials,
  Reviewed on = today, Stage = Client review is then allowed. Claude never approves a
  return on its own or on behalf of someone who isn't working.

**Gates while review applies:**

- Client review (the draft goes to the client) needs Review status = Approved.
- E-filed needs Review status = Approved as well as the signed e-file authorization
  (Form 8879 in the US, T183 in Canada, plus any provincial or state form).
- If the return changes after approval ("we found another slip"), set Review status back
  to Ready for review, or ask the reviewer whether the change needs another look.

## 8. Canadian practices

Everything above works the same for a Canadian firm: the Staff list, assignments, safe
saves, the Change Log and the review step don't depend on the country. The e-file gate
reads "signed T183" (and TP-1000 for Quebec returns) where a US firm has Form 8879, and
Waiting on can be CRA. SIN last-4 only, as everywhere else.

## 9. Removing someone

"Priya has left": list her open clients and offer to reassign them (one approval). Set
her Staff row Active = No, keep her initials in history and the log. Offer to remove her
from the Practice folder's sharing and from any client folders the firm made, after a
yes. Folders a client shared with her directly can only be changed by the client: draft
an email asking them to share with the firm address instead.
