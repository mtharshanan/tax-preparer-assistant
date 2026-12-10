# Email intake ("file the Patels' emails", "check email for client documents")

Some clients email their documents instead of using a shared folder. Email intake finds
those emails in the preparer's Gmail or Outlook, files each attachment into the client's
`Tax-<year>` folder with the same subfolders and naming the organizer uses
(`references/file-contract` section 1), remembers what it has already filed, and drafts an email
that gives the client the folder link.

Data: `structure/email-intake.json` (document keywords for US and Canadian slips, folder
numbers, naming, the log sheet). Ground rules from the skill's main file apply throughout: nothing is
saved, shared or emailed before the preparer approves the batch.

## 0. Before reading any email

- **Consent.** Roster Consent must be Signed and not expired, as for a review. Without
  it, list only what arrived (sender, date, number of attachments) and offer the consent
  reminder email. Don't save anything.
- **Mailbox.** Settings `Email platform` = Gmail or Outlook, and that connector is
  connected. Otherwise say which connector is missing and stop.
- **Folder.** The client's folder from the roster (`references/client-roster`, Folder types).
  The preparer needs edit access. If the client has no folder yet, or only a read-only
  one, offer to make one (step 5). Don't save anything until there is a folder.
- **Log.** The roster's `Email Intake` sheet (columns in `email-intake.json`
  `log_sheet`). Add it to the roster the first time, after the Settings sheet.

## 1. Know who the client is

A client can write from several addresses: both spouses, work and personal accounts, an
adult child sending for a parent. The roster holds them all:

- `Email`: the primary contact's address.
- `Other emails`: further addresses, separated by `;`, each optionally followed by the
  person's first name in parentheses, for example
  `<Anita's work address> (Anita); <Ravi's personal address> (Ravi)`.

An address belongs to exactly one client. If the preparer adds an address already on
another client's row, say which client has it and ask which one is right.

"Add Anita's work address to the Patels" adds it to `Other emails`. Copy addresses from the email's
sender field as the connector shows it in the full message (Gmail `get_thread`, Outlook
`read_resource`), never from a search preview.

## 2. Find the emails

**Window.** From the client's latest `Processed on` date in the log minus 7 days, or, the
first time, from `search.default_lookback_days` before today (or the date the preparer
gives). Re-reading a few days already processed is fine; the log stops repeats.

**Gmail.** `search_threads` with `from:(<all of the client's addresses, OR'd>)
has:attachment after:<YYYY/MM/DD>`, then `get_thread` on each result for every message,
its sender, subject, date and attachment list (name, MIME type, size, attachment id). A
thread can mix senders: keep only messages from the client's addresses.

**Outlook.** `outlook_email_search` with `sender` = each address and `afterDateTime`,
then `read_resource` on each message for the attachment list. Page
through `nextOffset` / `nextCursor`.

**Unknown senders** (only when the preparer runs intake for all clients, or asks): search
once for emails with attachments in the same window whose sender is on no roster row and
isn't the preparer, matching any `search.keywords` in the subject or file names. Gmail:
the `gmail_unknown_senders` query in `email-intake.json`. Outlook: a `query` search with
the keywords, dropping known senders from the results. These are never filed
automatically (step 3).

Also note, per message, any share links in the body from the `link_markers` services
(Google Drive, Dropbox, WeTransfer ...). They are listed, not opened.

## 3. Sort every attachment

Work through messages oldest first, so later corrections land after the originals.

1. **Already processed.** The log has a row with the same Message ID and Attachment:
   skip silently.
2. **Not a document.** Extension in `skip_extensions`, name in `skip_names`, or an inline
   image under `skip_inline_images_under_bytes` (logos, signatures): Skipped, not
   listed unless the preparer asks.
3. **Zip.** Held: ask before unpacking, as for a zip folder in `references/client-roster`.
4. **Too large.** Over the connector limit (`max_bytes_note`): Too large, listed with
   the email's link so the preparer can save it by hand.
5. **Unknown sender.** Sender on no roster row: Unknown sender. Show the sender address,
   display name, date, subject and attachment names. If the display name or subject
   resembles a household on the roster, say so as a hint, but file nothing until the
   preparer names the client. When they do, offer to add the address to that client's
   `Other emails` and process the message with that client's batch. "Not a client"
   logs it so it isn't asked again.
6. **Recognise the document** by `documents` keywords in the attachment's file name,
   then the email subject (matching rules in the `_about` of `email-intake.json`). A
   subject names one document for the whole email only when the email has a single
   attachment; with several, use each file name. Prefer the client's country (from the
   roster or organizer: US or Canada) when keywords tie. No match: 09 Unsorted.
7. **Opt-in content check.** Only when the roster says May open documents? = Yes, and
   only for attachments still unrecognised, or recognised but without a payer or
   person: open the first page to read the form type, the issuer's name, whose slip it
   is, and whether it is marked corrected or amended. Nothing else. Never copy amounts,
   SSNs, SINs, account numbers or addresses anywhere. Without consent, leave the file in
   09 Unsorted under its original name; the preparer can rename it later.
8. **Name it** with `naming.pattern`: `T4 - Acme Ltd - Anita.pdf`,
   `1099-INT - Chase.pdf`, `Charity receipts - Red Cross.pdf`. The person is the first
   name linked to the sending address when the slip is clearly theirs; for joint or
   household documents (1098, property tax) leave it out. Check the name against
   `forbidden_patterns` and remove any match.
9. **Duplicate or correction.** Compare with the log rows for this client and the files
   already in the target subfolder (list it once per batch, names and sizes only):
   - Same document, payer and person as an existing file, **same size**: Duplicate. Not
     saved; the log row points to the existing file.
   - The file name, subject or (with consent) the first page has a
     `correction_markers` word: **Corrected version**. Save next to the original with
     ` - corrected` added (` - corrected 2` for the next one). Never replace or delete
     the original; both stay, and the workpaper Documents sheet notes that the corrected
     one supersedes it.
   - Same document, payer and person, **different size**, no correction marker: ask
     the preparer per file: keep as corrected version, keep as a separate document
     (` - 2`), or skip. Propose "separate document" for receipts and statements,
     "corrected version" for slips.
   - Two attachments in the same batch that resolve to the same name follow the same
     rules against each other.

## 4. Show the batch and get one approval

One message per client, before anything is saved:

```
Patel (C001), 4 emails from 3 addresses, 7 attachments
  Save (5):
    02 Income / T4 - Acme Ltd - Anita.pdf          from Anita (work), Feb 21
    02 Income / T4 - City of Toronto - Ravi.pdf    from Ravi, Feb 23
    03 Investments / T5 - TD.pdf                    from Ravi, Feb 23
    02 Income / T4 - Acme Ltd - Anita - corrected.pdf  ("amended" in subject), Mar 2
    09 Unsorted / scan001.pdf                       not recognised
  Duplicate, not saved (1): T4 - City of Toronto - Ravi.pdf (resent Mar 1)
  Your call (1): Charity receipts - Red Cross.pdf already there, different size
  Links in emails, not followed (1): a Dropbox link from Ravi, Mar 3
```

The preparer can rename, move, drop or reassign any line. With several clients, show
them all and take one approval for the whole run. Unknown senders come last, as
questions.

## 5. Save (after approval)

**Make the folder if needed.** For a client without a usable folder, create one in the
preparer's storage, separate from the private `Clients/` folder so the workpaper is never
shared:

```
Tax Practice <year>/
  Client Folders/
    C001 Patel/
      Tax-<year>/                    the folder shared with the client
        02 Income/ ... 09 Unsorted/  only the subfolders that get a file
```

Create only the subfolders that receive a file, named exactly as in `folders` of
`email-intake.json`. Don't write the organizer's READ ME or START HERE files; the
organizer adds them if the client later sets up that folder. Set the roster's Folder
type to `Made by preparer`, Folder link, and leave Folder shared on blank until step 6.

**Save each file.**

- Gmail attachment: the Gmail connector's attachment tool (message id, attachment id,
  file name, MIME type).
- Outlook attachment: `read_resource` on the attachment, asking for it as a file.
- Google Drive: `create_file` with the file's content, the original MIME type,
  `disableConversionToGoogleType: true`, and the subfolder as parent. Check first that no
  file of that name exists; never overwrite.
- OneDrive: `sharepoint_upload_file` with `conflictBehavior: fail` into the subfolder.
- Local folder (also a Dropbox, Box or iCloud Drive synced folder): write the file;
  never overwrite.

Write a log row for every attachment in the batch, saved or not, with Processed on =
today. Stop and report if a connector fails; rows already written stay, so the next run
picks up where this one stopped.

**Optional mailbox label.** If the preparer said yes at setup (Settings
`Label filed emails`), add the label `Tax <year>/Filed` (Gmail) or category (Outlook)
to processed messages. The log, not the label, decides what was processed.

**Update the roster** (check for a newer copy first, `references/team` section 5; in team mode
add one Change Log row per client, such as "Filed 3 emailed documents"): Last folder
check stays as is; set Next action to "Review new
documents" when anything was saved, and Stage to Collecting docs if it was Consent
signed. Then offer "check the Patels" (`references/review`), which now finds the files in the
folder like any other.

## 6. Share the folder and draft the email back

For a folder the preparer made:

1. **Share.** Ask which of the client's addresses get access (default: the primary
   email and any address that sent documents) and whether as editor (recommended, so the
   client can add documents and fill the organizer) or viewer. List the addresses and
   wait for a yes; sharing reaches outside the practice. Then share the `Tax-<year>`
   folder only, never `Client Folders/` or `C001 Patel/`. Set Folder shared on.
   Dropbox, Box or iCloud Drive: nothing is shared from here, so give the steps and set
   Folder shared on when the preparer says it's done. Dropbox: right-click `Tax-<year>` >
   Share > email > "Can edit" > Share. Box: right-click > Share (or the Box website > Share >
   Invite) > email > Editor > Send. iCloud Drive (Mac): right-click > Share > Collaborate,
   "Only invited people", "Can make changes"; the client needs an Apple Account.
2. **Draft** the "Documents filed in your folder" email from
   `templates/follow-up-emails`, to the addresses chosen above, and save it as a
   draft. The email names how many documents were filed and the folder link, never
   document names with payers, amounts or identifiers.

For a folder the client shared, offer the same email without step 1 only if the preparer
wants the client told; otherwise the regular nudge after review covers it.

In team mode, share with the client's addresses as above; colleagues reach the folder
through the Practice folder, since `Client Folders/` sits inside it.

## Running it for everyone

"Check email for all clients" / "file emailed documents": run steps 2 to 4 for every
client in Consent signed, Collecting docs or Waiting on client, plus one unknown-sender
search, then one combined approval. In team mode, each person searches their own
mailbox (or the firm mailbox if that is the one connected). "Check my clients' email"
covers only clients Assigned to them, plus unknown senders; the log's Message ID keeps
two colleagues from filing the same attachment twice. Report one line per client afterwards ("Patel: 5
saved, 1 duplicate, 1 waiting on you").

## Privacy

- The email body is read only for its subject, sender, date, attachment list and links.
  Nothing from the body is copied into any file except the subject in the log, with
  SSN/SIN-like digit runs replaced by `###`.
- Attachments are moved into the folder as they are; saving a file is not reading it.
  Opening one follows rule 3 in the skill's main file.
- Never email documents back to the client or forward them. The folder link is the only
  thing sent, and only in a draft the preparer sends.
- If a client emails a full SSN or SIN, a password, or bank details in the body, say so
  to the preparer once (without repeating it), suggest asking the client to use the
  shared folder or a phone call in future, and copy none of it.
