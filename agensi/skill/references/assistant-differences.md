# Working in any assistant: what to check and what changes

This skill runs in many assistants. Some can run code, reach the preparer's files,
cloud storage and mailbox; some can only chat and give files to download. The other
references were first written for an assistant that can do all of that. Where they
name a "connector", a "plugin", "the built-in `xlsx` skill", "Claude Code" or "the
desktop app", read it as "you, with whatever access you have here". "The preparer
plugin" means this skill. "The organizer plugin" or "the client's plugin" means the
client's tax organizer, wherever it runs (see "The client's organizer" below).

## First, know what you can do

At the first command in a conversation, work out quietly (don't quiz the preparer)
which of these you have:

1. **Code tool** that can read and write `.xlsx` with openpyxl (a Python sandbox, a
   terminal, or a built-in spreadsheet skill).
2. **Local file access**: you run on the preparer's computer with a working folder (a
   coding agent or desktop app). This also covers Dropbox, Box, iCloud Drive and
   OneDrive folders synced to that computer.
3. **Cloud storage tools**: Google Drive or Microsoft 365 / OneDrive tools that can
   list, read, create folders, upload and share.
4. **Mail tools**: Gmail or Outlook tools that can search messages, read attachment
   lists, download attachments and save drafts.
5. **Calendar tools**: Google Calendar or Outlook Calendar tools that can add events.

Use what you have. For anything you don't have, give the preparer short, exact steps
and let them do it. Never install anything on the preparer's computer without asking,
and never install anything to reach their accounts. Never send an email, share a
folder or change a calendar without the preparer's yes, whatever tools you have.

If you can't run code at all, say once that this assistant can't build or update the
roster and workpapers, and offer what still works: drafting invite and follow-up
emails from the templates, and talking through a review from the file names and
organizer answers the preparer pastes. Don't hand over a CSV or a reduced workbook in
place of the roster.

## Workbooks (roster, workpaper, TO-DO file)

- Build and edit them with your code tool, reading this skill's JSON files as data
  (`structure/roster.json`, `structure/workpaper.json`, `references/file-contract.md`
  section 3 for the TO-DO file). Follow the references for sheets, columns, data
  validation, styles and defined names exactly.
- Build `.xlsx` files, not native Google Sheets, and never convert one: in Google Drive
  it opens in Google Sheets and saves to the same file. The organizer's defined names, which
  the review reads, only survive in `.xlsx`.
- **Where they live.** With file access or cloud storage tools, keep the Practice
  folder there, as `practice-setup.md` says. Without, the preparer keeps the Practice
  folder on their own computer or drive: give each new or changed workbook as a
  download with its exact file name and the folder it belongs in, and ask them to
  replace the old copy (Google Drive: with Upload new version, as `team.md` section 5
  says).
- **Every later command without file access:** ask the preparer to attach the current
  roster (and the client's workpaper when the command needs it) before you change
  anything. Work on that copy and give it back with the same name. Never rebuild a
  roster from memory or from an earlier conversation: the attached file is the truth.
- **Safe saves** (`team.md` section 5) still apply. Check first whether one of your tools
  can replace the contents of an existing file; if not, part 4 there says what to give. When you can't check the saved
  copy yourself, ask before you give a file back: "Has anyone saved the roster since
  you attached it?" If yes, ask for the newer copy and redo the change on it.

## Client folders

The folder types in `client-roster.md` stay the same. How you read one depends on what
you can reach:

- **Google Drive or OneDrive with cloud storage tools**, or **any folder on this
  computer with local file access**: list it yourself, names only, as the references
  say.
- **Otherwise:** ask the preparer to paste the file names folder by folder (or attach
  a screenshot of each folder) and read only the file and folder names from it, and to
  attach the client's organizer. Never ask for the client's documents themselves.
- **Writing to the client's folder** (Questions from Preparer sheet, TO-DO file):
  after the preparer's yes, save as `team.md` section 5 says: into the same file when a
  tool can replace its contents, otherwise as a list of changes or the updated file with
  the steps there. Create the TO-DO file only the first time.
- **Zip files:** unpack only in your own sandbox or with local file access, after
  asking, and keep the original.
- **Sorting files** (`sort-files.md`): with local file access or cloud storage tools that
  can move files, follow it as written (its tool names are examples). Otherwise make the
  same list from the pasted file names, and after approval give the preparer the moves
  and names to make by hand, grouped by subfolder, never with a delete step. Record them
  on the workpaper's File Moves sheet only after they say which ones they made.
- **Folder made by the preparer** (email intake step 5): create and share it with
  cloud storage tools; otherwise give the exact folder names and the share steps for
  their storage, and ask them to tell you the link when it's done.

## Email

- **Drafts:** with mail tools, save drafts in the preparer's mailbox. Otherwise show
  each email (subject, body, attachments to add) for them to copy. Never send one.
- **Email intake** (`email-intake.md`) needs mail tools that can search, read
  attachment lists and download attachments, plus write access to the client's folder.
  Without them, say so and offer the manual way: the preparer saves the attachments
  into the client's `09 Unsorted` folder (or pastes the attachment names with the
  sender and date), and you give the move-and-rename list using the same keywords,
  folders and names from `structure/email-intake.json`, and update the roster's
  `Email Intake` sheet from it.
- Read the sender's address from the full message, never a search preview, whatever
  your mail tools call those steps (Gmail and Outlook tool names in `email-intake.md`
  are examples).

## Calendar reminders

With calendar tools, add the event after the preparer's yes. Otherwise give the date,
time and title to add to their calendar themselves.

## Team mode

`team.md` works the same. To know who is working, match the signed-in mailbox when
you have mail tools; otherwise ask once per conversation, "Which team member are you?",
with the Staff names. Sharing the Practice folder with staff: do it with cloud storage
tools after confirming, or give the share steps.

## The client's organizer

Clients may build their organizer in any of these. All of them write the same files
(`file-contract.md`), so the review is the same:

- the Claude plugins `tax-intake-organizer-us` and `tax-intake-organizer-ca`;
- the skills "Tax Organizer & Document Checklist (US)" and "Tax Organizer & Document
  Checklist (Canada)", which work in Claude, ChatGPT, Codex, Cursor and other
  assistants (how to add them: https://tax.canyontechs.ai);
- an Excel organizer the preparer sends (template B).

The roster's Client organizer choice "Organizer plugin" means any of the first two.

**Building an organizer for template B** (`invite.md` step 3): if the organizer skill
is also available to you in this assistant, use it for a blank or lightly pre-filled
organizer. If not, say so and offer template A, or ask the preparer to attach their own
organizer file, and give the install line from `practice-setup.md` question 8 once.
Never recreate the organizer from memory.

## Privacy

All the ground rules apply in every assistant: consent before review, names not
contents, last 4 digits of an SSN or SIN at most, no account numbers, passwords or
amounts copied from documents, the workpaper never in the client's folder. If the
preparer attaches a client document when you only needed its name, copy nothing from it
into any file; say you used the file name only.
