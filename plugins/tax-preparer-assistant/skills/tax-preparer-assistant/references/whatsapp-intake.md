# WhatsApp intake ("file the WhatsApp documents", "check the WhatsApp inbox")

Some clients send their documents by WhatsApp. Claude can't read WhatsApp: chats are
end-to-end encrypted and there is no WhatsApp connector. So the preparer puts what came
in into one **WhatsApp Inbox** folder for the whole practice, and Claude files each
document into the right client's `Tax-<year>` folder, the same way email intake does.

Data: `structure/whatsapp-intake.json` (inbox, chat export formats, WhatsApp file names,
the log sheet) plus `structure/email-intake.json` for document keywords, folders,
correction markers and naming. Ground rules from the skill's main file apply throughout: nothing is
saved, moved or shared before the preparer approves the batch.

## 0. Setup (once)

- **Inbox.** Create `WhatsApp Inbox/` inside the Practice folder (same storage) and
  record it in Settings `WhatsApp inbox`. It is private to the practice, like
  `Clients/`; never share it with a client. In team mode colleagues reach it through
  the Practice folder.
- **Roster.** Fill the `WhatsApp` column for clients who use WhatsApp: the phone
  numbers they message from and the chat names as they appear in the preparer's phone,
  separated by `;`, each optionally followed by the first name in parentheses:
  `<Anita's mobile number> (Anita); Ravi Patel (Ravi)`. Matching rules: `matching` in
  `whatsapp-intake.json`. An entry belongs to one client only.
- **Tell the preparer how to get files in**, once, in plain steps
  (`chat_export.how_to`):
  1. **Best: export the client's chat with media** into the inbox. The export carries
     each sender, date and caption, so Claude knows whose document it is and often what
     it is. One export per client chat; re-exporting later is fine, the log skips what
     was already filed.
  2. **Single files:** save the attachment from WhatsApp into a subfolder of the inbox
     named for the client (`WhatsApp Inbox/Patel/`). The subfolder tells Claude whose it
     is. Files saved loose in the inbox root, with no chat export, are asked about.
  3. **WhatsApp Desktop or Web:** documents saved there land in the computer's usual
     folder for saved files. Either move them into a client subfolder, or say "check my
     saved WhatsApp files" (only when Claude runs on that computer). Claude
     then looks only at files with WhatsApp's own names (`media_names`), and asks
     whose each one is.
- Suggest, once and only if it comes up: a separate WhatsApp Business number (the free
  app) keeps client chats apart from family ones. Not required.

## 1. Before opening anything

- **Consent.** Roster Consent must be Signed and not expired, as for email intake. For a
  client without it, list only what arrived (sender, date, number of files) and offer
  the consent reminder email. Don't move or save anything for that client.
- **Folder.** The client's folder from the roster, with edit access. No folder yet, or a
  read-only one: offer to make one, as in `references/email-intake` step 5.
- **Log.** The roster's `WhatsApp Intake` sheet (`log_sheet` columns). Add it the first
  time, after the Email Intake sheet if there is one, else after Settings.

## 2. Read the inbox

List the inbox once (names, sizes, modified dates), including client subfolders. Skip
the `Filed/` subfolder and anything the log already has (same Source and Item).

- **Chat export zip** (`zip_names`): unpack it in your own working space, or a local
  folder next to it, never into a client's folder. Keep the zip. If the zip has no chat
  text file, treat its files as loose files.
- **Chat text** (`text_names`, inside a zip or next to its media): read it only for
  message lines that carry an attachment, plus their captions (`caption_rule`). Don't
  read, quote or summarise the conversation itself. Get the sender, date and file name
  of each attachment from `line_rules`.
- **Files in a client subfolder**: client known; sender = "Client subfolder".
- **Loose files in the inbox root** with no chat text: client unknown (step 3, rule 4).
- **The computer's saved-files folder** (only when the preparer points to it):
  `saved_files_note`.

## 3. Sort every file

Oldest message first, so later corrections land after the originals.

1. **Already processed.** Log has the same Source and Item: skip silently.
2. **Not a document.** `skip_extensions`, stickers: Skipped (`skip_note`).
3. **Missing from export.** An attachment line with no file: Missing from export.
   Listed per client so the preparer can ask for a resend (`limits_note`).
4. **Whose is it?**
   - A client subfolder decides it.
   - Otherwise match the sender (phone number, then chat name) against the roster's
     `WhatsApp` column, then `Phone`.
   - In a group chat, each message's sender decides. A chat between the preparer and
     one client also covers messages the client forwards from a spouse.
   - No match: **Unknown sender**. Show the sender name or number, chat name, date,
     caption and file names. If the name resembles a household on the roster, say so
     as a hint only. When the preparer names the client, offer to add the number or
     chat name to that client's `WhatsApp` column. "Not a client" logs it so it isn't
     asked again. The preparer's own messages in the chat are never filed.
5. **Recognise the document** with `email-intake.json` `documents` and its matching
   rules: the file name first (after dropping an iPhone number prefix,
   `prefix_note`), then the caption. WhatsApp's own names (`media_names`) say nothing,
   so for those the caption is all there is. Prefer the client's country on a tie.
6. **Opt-in content check**, exactly as in `references/email-intake` step 3.7: only with May
   open documents? = Yes, only for files still unrecognised or without a payer or
   person, first page only, form type, issuer, whose slip, corrected or not. Never copy
   amounts or identifiers.
7. **Name it** with `email-intake.json` `naming`. Photos that are pages of one document
   follow `page_photos_rule`. An unrecognised file with a WhatsApp name gets
   `generic_name` (`WhatsApp photo - Anita - 3.jpg`) in 09 Unsorted, never its WhatsApp
   name, since the date in it would look like a wrong-year document. Other unrecognised
   files keep their own name, cleaned of SSN/SIN-like digit runs.
8. **Duplicate or correction**: the same rules as `references/email-intake` step 3.9, against
   the log, the Email Intake log and the files already in the target subfolder. A
   client who sends the same slip by email and by WhatsApp gets it filed once.

## 4. Show the batch and get one approval

One block per client, before anything is saved, in the same shape as email intake:

Example (one line per file):

- **Patel (C001)**, WhatsApp: 1 chat export + 2 files in Patel/, 9 files
- Save (6):
  - 02 Income / T4 - Acme Ltd - Anita.pdf, caption "T4 from work", Feb 21
  - 06 Deductions & Health / Charity receipts - p1.jpg, 2 photos, caption "donations"
  - 06 Deductions & Health / Charity receipts - p2.jpg
  - 05 Home & Property / Property tax.pdf, from the Patel/ subfolder
  - 09 Unsorted / WhatsApp photo - Ravi - 1.jpg, no caption
  - 02 Income / T4 - City of Toronto - Ravi - corrected.pdf, "revised", Mar 2
- Duplicate, not saved (1): T4 - Acme Ltd - Anita.pdf (also emailed Feb 20)
- Not filed (1): 2 voice notes, Feb 22
- Missing from export (1): document from Ravi, Jan 30; ask him to resend

Unknown senders come last, as questions. The preparer can rename, move, drop or
reassign any line. With several clients, one approval for the whole run.

## 5. Save (after approval)

- Make the client's folder first if needed (`references/email-intake` step 5).
- Copy each file into its subfolder under its new name: Google Drive `create_file`
  with the content, the original MIME type and `disableConversionToGoogleType: true`;
  OneDrive `sharepoint_upload_file` with `conflictBehavior: fail`; a local or synced
  folder by writing the file. Never overwrite.
- Write a log row for every file in the batch, saved or not, with Processed on = today.
  Stop and report if a connector fails; rows already written stay.
- **Tidy the inbox.** The inbox holds client documents, so it shouldn't keep them
  longer than needed. Offer to move what was filed into `WhatsApp Inbox/Filed/` (where
  the storage allows moving; Google Drive may refuse to move files Claude didn't make,
  so then list them for the preparer). Never delete. Suggest once per season that the
  preparer deletes `Filed/` and the same files from their phone or computer when the
  return is accepted, as their WISP says.
- **Roster** (check for a newer copy first, `references/team` section 5; in team mode one
  Change Log row per client, such as "Filed 4 WhatsApp documents"): Next action
  "Review new documents" when anything was saved; Stage Collecting docs if it was
  Consent signed. Then offer "check the Patels" (`references/review`).

## 6. Let the client know

Nothing is sent from here, and never by WhatsApp. Offer either:

- the "Documents filed in your folder" email (`templates/follow-up-emails`), as a
  draft, after sharing a folder the preparer made (`references/email-intake` step 6); or
- the short "WhatsApp reply" text from the same file, for the preparer to paste into
  the chat. It gives the count and the folder link, never document names with payers,
  amounts or identifiers.

## Running it for everyone

"Check the WhatsApp inbox" / "file WhatsApp documents": steps 2 to 4 for everything in
the inbox, grouped by client, unknown senders last, one approval. In team mode anyone
can run it; the log keeps two colleagues from filing the same file twice, and "file my
clients' WhatsApp documents" covers only clients Assigned to them. Afterwards, one line
per client ("Patel: 6 saved, 1 duplicate, 1 to resend").

## Privacy

- The chat text is read only for attachment lines and their captions. Nothing from the
  conversation goes into any file except the caption in the log, with SSN/SIN-like
  digit runs replaced by `###`. The chat text and zip are never copied into a client's
  folder.
- Saving a file into the client's folder is not reading it; opening one follows rule 3
  in the skill's main file.
- If a caption or nearby message holds a full SSN or SIN, a password or bank details,
  tell the preparer once (without repeating it), suggest asking the client to use the
  shared folder or a call instead, and copy none of it.
- Phone numbers are stored only in the roster (`Phone`, `WhatsApp`), never in a
  client's folder or an email.
