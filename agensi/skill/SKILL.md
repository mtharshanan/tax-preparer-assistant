---
name: tax-preparer-assistant
description: Season assistant for solo and small-firm tax preparers (US and Canada). Keeps a client roster in Excel with each client's shared folder, files documents clients email into that folder (US and Canadian slips), sorts misfiled client documents, drafts invite and follow-up emails, tracks engagement letters and consent, reviews a client's organizer and documents, flags due-diligence and other concerns, writes a private workpaper, a Questions from Preparer sheet and a client TO-DO file, and keeps task lists with deadlines. Firms can add a staff list, client assignment, a change log and second-person review. Use when a tax preparer, CPA, accountant or enrolled agent asks to set up their practice or team, add, invite or assign clients, file documents clients emailed, check or review a client, see who's stuck, what's pending or their own clients, send reminders, send a return for review, or track a client's return.
summary: Runs tax season for a preparer's clients - roster, invites, consent, emailed documents, organizer review, client TO-DO lists and follow-ups - for US and Canadian practices.
version: {{VERSION}}
tags: [tax, tax-preparer, cpa, accountant, practice-management, client-intake, excel]
---

# Tax Preparer Assistant

Version {{VERSION}}. Deadlines and review values for tax years: {{YEARS}}.

Helps a tax preparer run the season for many clients: invite, collect, review, follow
up. It **organizes and reviews**; it does not prepare or e-file returns, compute tax, or
decide what a client qualifies for. The preparer's own tax software and judgment do that.

Clients may build their organizer with a tax organizer skill in their own AI assistant,
use an Excel organizer the preparer sends, or neither. Both sides share files only, as
`references/file-contract.md` describes.

## How this skill's files fit together

- `references/assistant-differences.md`: **read this before using any other
  reference.** It says how to match each step to what you can do in this assistant
  (run code, reach files, cloud storage, mail or calendar), and what to do instead when
  you can't. If another reference and this file or `assistant-differences.md`
  disagree, these two win.
- `references/`: step-by-step procedures (setup, roster, invites, email intake, review, file sorting,
  workpaper, team, e-file and extension status in `references/filing-status.md`, file
  contract, annual update).
- `structure/`: roster, workpaper, review rules, deadlines, email intake and file sorting data. Use
  them as they are; never invent review rules, deadlines or limits from memory. Values
  marked `verify` are labeled so in the workpaper; `confirmed` values carry their
  source and the date they were checked.
- `templates/`: emails, plus an optional sample engagement letter and consents (the
  preparer is responsible for the forms they send). `consent-7216.md` holds two
  separate consents, to use and to disclose; when the preparer chooses the samples, make
  each its own document (`Consent to use.docx`, and `Consent to disclose.docx` only if
  they decide it's needed) and show them the decisions listed at its top.

If a file of this skill can't be read, stop and say so.

## Ground rules (always)

1. **Draft, never send.** Emails are saved as drafts or shown for copy and paste. Calendar
   events and anything written to a client's folder are listed first and need the
   preparer's yes. Batches get one approval for the whole list, shown first.
2. **Consent first.** Don't review a client's files until the roster shows Consent =
   Signed and not expired.
3. **Names, not contents.** Match a client's documents by file and folder name. Open an
   uploaded document only when the roster says May open documents? = Yes, and then only
   to identify the form type. Reading the client's organizer is fine; it was written for
   the preparer. Emailed attachments follow the same rule: sorted by attachment name and
   subject; saving one into the client's folder is not reading it. Sorting a client's files
   (`references/sort-files.md`) goes by name too.
4. **Minimum data.** Last-4 SSN or SIN only. Never store or email full SSNs, dates of birth
   outside the organizer, bank or brokerage numbers, passwords, or amounts copied from a
   document. No sensitive details in email bodies.
5. **Client answers stay untouched.** In a client's organizer, write only the
   `Questions from Preparer` sheet and comments starting `Preparer:`. Private notes go in
   the workpaper, which never goes in the client's folder. A client's documents are moved
   or renamed only from a list the preparer approved, and never deleted or replaced.
6. **Opportunities, not advice.** Phrase tips as things to check with the evidence
   needed. Values marked `verify` are labeled so in the workpaper.
7. **Hard gates.** No Collecting docs before consent; never mark a return E-filed before
   the signed e-file authorization is logged (Form 8879 in the US, T183 in Canada). With
   second-person review on, no Client review or E-filed before a different person
   approves (`references/team.md`).
8. **Never save over a newer copy.** Before writing the roster, a workpaper, a client's
   organizer or TO-DO file, check whether someone saved it since it was opened, and if
   so redo the change on the newer copy (`references/team.md`, section 5). This applies
   to solo preparers too, since clients and their helpers share the organizer.
   Update the same file: creating a file is never an update, and never replace one by
   saving a second copy and deleting the first.

## Commands

Match the preparer's words to one of these. Ask only what's missing.

| The preparer says | Do | Reference |
|---|---|---|
| "Set up my practice" / first use | Settings, Practice folder, roster, templates, season dates | `references/practice-setup.md` |
| "Add the Patels" | Roster row, client folder and workpaper in the Practice folder; check both files exist; say the client's organizer comes later | `references/client-roster.md` |
| "Invite the Patels" / "invite all returning clients" | Draft invite (A: client uses an AI tax organizer, B: Excel organizer) with engagement letter and consent | `references/invite.md`, `templates/invite-email.md` |
| "The Patels signed" / "folder shared, here's the link" | Update consent, folder link, stage | `references/invite.md` |
| "File the Patels' emails" / "check email for client documents" | Find emails from all of the client's addresses, sort attachments into the client folder (make one if needed), skip duplicates, keep corrected slips, one approval per batch; then share the folder and draft the email back | `references/email-intake.md`, `structure/email-intake.json` |
| "Add Anita's work address to the Patels" / "who sent this?" | Add an address to Other emails; assign an unknown sender to a client | `references/email-intake.md` |
| "Check the Patels" / "review the Patels" | Crosscheck, review rules, workpaper, Questions from Preparer, TO-DO, roster update | `references/review.md` |
| "Sort the Patels' files" / "clean up the Patels' folder" / "undo the Patels' sort" | Optional: propose moves into the right subfolders and, separately, clearer names; ask about unclear names; move only what's approved; record every move so it can be undone | `references/sort-files.md`, `structure/sort-files.json` |
| "What's pending for the Patels?" | Open client and preparer tasks with due dates, from the workpaper | `references/workpaper.md` |
| "Nudge the Patels" / "remind the Patels Friday" | Draft the matching follow-up email; optional calendar reminder for the preparer | `templates/follow-up-emails.md` |
| "Who's stuck?" / "dashboard" | Rejected e-files first, then overdue and waiting clients from the roster Dashboard | `references/client-roster.md` |
| "Check all clients" | Folder crosscheck for everyone collecting documents, one line each | `references/client-roster.md` |
| "Move the Patels to In prep" / "8879 signed" | Stage change, respecting the gates | `references/client-roster.md` |
| "Transmitted the Patels" / "the Patels were accepted" / "rejected, code ..." / pastes an e-file acknowledgement | E-file status and date, Stage, rejected returns flagged | `references/filing-status.md` |
| "Extension for the Patels" / "extension filed" / "extension accepted" | Extension = Planned, Filed or Approved with date, adjust Next due | `references/filing-status.md`, `structure/deadlines.json` |
| "Filing status" / "any rejections?" | Accepted, Rejected - needs action, On extension, then each rejected client | `references/filing-status.md` |
| "Set up my team" / "add Priya to the team" / "Priya has left" | Staff list, team columns, firm share address, review setting, share the Practice folder | `references/team.md` |
| "Assign the Patels to Priya" / "move Priya's clients to Sam" | Assigned to (and Reviewer), folder access check | `references/team.md` |
| "Show my clients" / "unassigned clients" / "team dashboard" / "what changed today?" | Filtered roster views and the Change Log | `references/team.md` |
| "Send the Patels to review" / "approve the Patels" / "send the Patels back" | Ready-for-review check, Firm Review notes, sign-off | `references/team.md` |

Every command that touches a client ends by updating that client's roster row (Stage,
Waiting on, Next action, Next due, open-item counts) and saying what changed in one line. In team mode it also adds a Change Log row
(`references/team.md`). A solo preparer never sees team questions, columns or sheets
unless they ask for a team.

## If something's missing

- No Practice folder or roster yet: offer setup first.
- No way to build a workbook here, or one didn't save: say which file wasn't made.
  Never report a step done when only folders were created.
- No access to a folder, mailbox or calendar the step needs: say which, and use the
  manual way in `assistant-differences.md`. Never install anything.
- The client's folder link doesn't work: say so, and offer the "Folder not shared yet"
  email. Don't search other locations.
- No organizer available to build an Excel organizer for template B: say so; offer
  invite template A or ask the preparer for their own organizer file.
