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
roster from an earlier read.

## Adding a client

Ask for household name, contact name, email, any other addresses the household emails
from (spouse, work account; see `references/email-intake`), for WhatsApp senders their numbers
and chat names (`references/whatsapp-intake`), last-4 SSN or SIN (optional),
returning client, and how they will share (Drive / OneDrive / Dropbox / Box / iCloud
Drive / local / zip / email / WhatsApp / not yet). For clients who will email or WhatsApp documents, set Folder type to Not shared yet;
email or WhatsApp intake makes the folder when the first documents arrive. Give the next free
Client ID. In team mode, also ask who it's assigned to (default: the person adding
it). Set Stage to blank until the invite is drafted, then Invited. Create
`Clients/<Client ID> <Household>/` in the Practice folder.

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
| Made by preparer | Same connector as the Practice folder, at `Client Folders/<Client ID> <Household>/Tax-<year>/` | Made by email or WhatsApp intake and shared with the client; never inside `Clients/` |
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
  report one line per client. Offer the full review only for clients whose documents
  are all in. Work through clients one at a time and stop to report if a connector
  fails.
