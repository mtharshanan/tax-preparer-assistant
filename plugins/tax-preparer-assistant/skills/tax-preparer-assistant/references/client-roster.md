# Client roster

`Client Roster <year>.xlsx` in the Practice folder. Layout: `structure/roster.json`.

## Building it

- **Clients** sheet: one column per `columns` entry, header row bold, frozen at C2,
  filter on. `choice` columns get data validation lists; `stage` gets the stage names
  from `stages` (11; In review is added only in team mode); `date` columns a date format; `currency` a currency format. Yellow
  input style as in the organizer (yellow fill, blue text) on every column except
  Client ID.
- **Dashboard** sheet: formulas only.
  - One row per stage: name, `=COUNTIF(Clients!<stage col>, <name>)`.
  - Overdue: `=COUNTIFS(Clients!<next_due col>,"<"&TODAY(),Clients!<stage col>,"<>Post-filing")`.
  - Due in 14 days, Waiting on client, Consent not signed, Extensions planned.
  - A "Who's stuck" block: clients Waiting on client whose Last folder check is more than
    `nudge_days` old.
- **Settings** sheet: label in column A, value in column B, each value named
  `S_<id>` so other formulas can use it.
- Entries marked `"team": true` in `roster.json` (Staff and Change Log sheets, the team
  columns, In review, team Settings rows, the Dashboard team block) are left out unless
  the firm has turned on team mode (`references/team`).

**Saving.** Read the roster, change only the rows and cells the command touches, and
check for a newer copy before saving (`references/team`, section 5). Never write back a whole
roster from an earlier read, and never save a second roster: the same file is updated, or
the preparer gets one updated roster at the end of the session.

## Adding a client

1. **Ask** for household name, contact name, email, any other addresses the household
   emails from (spouse, work account; see `references/email-intake`), last-4 SSN or SIN
   (optional), US or Canadian return, returning client, and how they will share (Drive /
   OneDrive / Dropbox / Box / iCloud Drive / local / zip / email / not yet). In team
   mode, also ask who it's assigned to (default: the person adding it).
2. **Roster row.** Open `Client Roster <year>.xlsx`; if it isn't in the Practice folder,
   say so and offer practice setup first. Add the row with the next free Client ID.
   Stage stays blank until the invite is drafted, then Invited. For clients who will
   email documents, set Folder type to Not shared yet; email intake makes their
   `Tax-<year>` folder when the first documents arrive.
3. **Preparer folder.** Create `Clients/<Client ID> <Household>/` in the Practice folder.
4. **Workpaper.** Build `Workpaper <year> - <Client ID> <Household>.xlsx` in that folder
   now (`references/workpaper`): Summary filled from the roster row, the other sheets
   with headers and blank rows. The review fills it later.
5. **Check before reporting.** List the client folder and confirm the workpaper is
   there, and re-open the roster to confirm the new row. If either is missing (the
   `xlsx` skill isn't available here, or a save failed), say which file wasn't made and
   why. Never report the client as added when only folders were created.
6. **Report** in a few lines: the Client ID, the roster row, the folder and workpaper
   paths, then: "The client's organizer spreadsheet (`00 START HERE ...`) isn't made at
   this step. The client builds it in their own `Tax-<year>` folder with the free
   organizer, or say 'invite <Household>' and I'll build one to attach." Suggest the
   invite as the next step.

Adding a client never creates the client's `Tax-<year>` folder or its numbered
subfolders: the client's organizer makes those (`references/file-contract`), or email
intake does when documents arrive by email. Inside `Clients/<id>/` there are no numbered
subfolders, except in an unpacked zip or a sorted copy (`references/sort-files`).

Never store a full SSN or SIN, date of birth, bank or brokerage numbers, or anything copied out
of a client document in the roster. If the preparer pastes one, keep only the last 4
digits and say so.

## Folder types

| Folder type | How Claude reads it | Notes |
|---|---|---|
| Google Drive | Google Drive connector: list files in the shared folder and its subfolders | Needs the client to share the folder with the preparer's Google account |
| OneDrive | Microsoft 365 connector: list the shared folder | Shared folders may appear under "Shared with me" |
| Dropbox, Box, iCloud Drive | Local file access to the preparer's synced copy: once the preparer accepts the share it syncs to their computer (Dropbox folder, Box Drive, iCloud Drive "Shared") | No connector; needs Claude on that computer. Record the local path; keep the client's web link in Notes if they sent one |
| Local folder | Local file access to the path | For clients who handed over files in person |
| Made by preparer | Same connector as the Practice folder, at `Client Folders/<Client ID> <Household>/Tax-<year>/` | Made by email intake (`references/email-intake`) and shared with the client; never inside `Clients/` |
| Zip file | Preparer saves the zip to `Clients/<id>/`; Claude unpacks it to `Clients/<id>/Tax-<year>/` and records that path | Ask before unpacking; keep the original zip |
| Not shared yet | Nothing to read | Draft the "Folder not shared yet" follow-up |

A roster built before v0.5.0 lacks the Dropbox, Box and iCloud Drive choices: add them to
the Folder type validation list before recording one.

Store the link exactly as given. When a link stops working, say so and draft the
"Folder not shared yet" email rather than guessing another location.

## Moving a client along

Every command that changes a client updates Stage, Waiting on, Next action, Next due and
the open-item counts in the same edit. Stage moves only forward along `next`, except
In prep ↔ Waiting on client and, with second-person review, In prep ↔ In review
(In prep's next is then In review). Hard gates:

- **Collecting docs** needs Consent = Signed (or the preparer confirms it is on file
  elsewhere).
- **E-filed** needs Stage 8879 signed first (the signed Form 8879 in the US, T183 in
  Canada). Claude never marks a return e-filed without it.
- **With second-person review** (`references/team`, section 7): Client review and E-filed need
  Review status = Approved by someone other than Prepared by.

## "Who's stuck?" and "Check all clients"

- In team mode, each line also shows the assignee's initials, and "my" versions
  ("check my clients") cover only clients Assigned to the person working (`references/team`).
- "Who's stuck?": read the Dashboard and list, oldest first, clients overdue or waiting
  more than `nudge_days`, with one suggested action each.
- "Check all clients": run the folder crosscheck (`references/review`, steps 1 to 3 only) for
  every client in Collecting docs or Waiting on client, update their roster rows, and
  report one line per client, with the number of files out of place if any ("sort the
  Patels' files" fixes them). Offer the full review only for clients whose documents
  are all in. Work through clients one at a time and stop to report if a connector
  fails.
