# Practice setup (first run)

Run once per preparer, and again at the start of each season.

## 1. Ask, in one message

1. Your name, firm name, credentials, and the email clients should reply to.
2. Email and calendar: Gmail + Google Calendar, Outlook + Outlook Calendar, or neither
   (drafts shown for copy and paste).
3. Where to keep the **Practice folder**: Google Drive, OneDrive, Dropbox, Box, iCloud
   Drive, or a local folder. Dropbox, Box and iCloud Drive use the folder they sync to
   this computer (no connector), so they need Claude running there (desktop app or Claude
   Code); find it (the Dropbox or Box folder in their home folder, or under CloudStorage
   in their Library folder on a Mac; iCloud Drive under Mobile Documents in the Library
   folder, or an iCloudDrive folder on Windows) and ask for access. Ask them to keep it
   available offline.
   For Google Drive, check first whether your tools can replace the contents of an existing
   file (`references/team`, section 5). If they can only create files, recommend the
   Google Drive folder synced to this computer, because the roster changes with almost
   every command; otherwise the preparer uploads an updated roster after each session.
   This is the preparer's private space. It never goes inside a client's folder.
4. Tax year (default: the latest year in `structure/deadlines.json`).
5. Do you have a written information security plan (WISP)? The FTC Safeguards Rule
   expects paid preparers to keep one. If not, offer a one-page outline to start from
   (section 4) and record "In progress".
6. The date you want client documents by (default March 1).
7. Do any clients email you their documents? If yes, email intake can file them
   (`references/email-intake`). Ask whether to label processed emails `Tax <year>/Filed`
   (Settings `Label filed emails`, default No).
8. Will you build organizers for clients yourself (for clients who won't use an AI
   assistant, or to fill one in with them)? Record US, Canada, Both or No in Settings
   `Organizers for clients`. If yes and the organizer isn't available here, say once:
   "The free organizer is in the plugin directory:
   tax-intake-organizer-us for US clients, tax-intake-organizer-ca for Canadian
   clients." Don't add it yourself.

Check the needed connectors are connected (Google Drive / Gmail / Google Calendar, or
Microsoft 365). If one is missing, say which and offer copy-and-paste for that step.
Never add tools or connectors yourself.

## 2. Create the Practice folder

`Tax Practice <year>/` holds:

- `Client Roster <year>.xlsx`: roster, dashboard, settings
- `Templates/`: `Engagement letter.docx` (from templates/engagement-letter) and
  `Consent to use.docx` and, only if the preparer decides it's needed,
  `Consent to disclose.docx` (the two separate consents in templates/consent-7216; show
  the preparer the decisions listed at its top, and fill in its TIGTA email placeholder)
- `Clients/`: one folder per client, such as `C001 Patel/`, for the workpaper, unpacked
  zips and notes
- `Client Folders/`: only if needed, the `Tax-<year>` folders made for clients who email
  documents, such as `C001 Patel/Tax-<year>/`, each shared with that client only

Build `Client Roster <year>.xlsx` from `structure/roster.json` (see
`references/client-roster`) and fill the Settings sheet. Before going on, list the
Practice folder and confirm the roster file is there; if it isn't, say so and stop.

Ask once: "Do you want to use your own engagement letter and consent form, or start
from the plugin's samples?" The preparer chooses and is responsible for the documents
they send; the plugin only tracks whether they were sent and signed.

- **Own forms** (recommended for established practices): record their paths in Settings.
- **Samples**: make the two Word documents in `Templates/` from the samples in
  `templates/` (the `docx` skill), with the firm details filled in, and say once: "These are samples, not legal advice. You're
  responsible for adapting them to your practice and the current rules before sending."
  Record "Samples" in Settings. No further reminders.

If someone else works with the preparer (a partner, a second preparer, an assistant or
a reviewer), say once at the end of setup: "If others work with you, say 'set up my
team' any time." Don't ask about a team otherwise; a solo practice needs nothing more.

## 3. Add calendar dates (if a calendar is connected)

From `structure/deadlines.json`, offer to add the season dates as all-day events on the
preparer's calendar, titled "Tax: <what>". Ask once; list them first. Skip any that
already exist with the same title and date.

## 4. WISP outline (only if asked)

A one-page outline with headings to fill in: responsible person; where client data is
stored (Practice folder, client folders, tax software, email); who has access; device
security (encryption, screen lock, updates, multi-factor sign-in); how client files are
shared (shared folders or portal, never plain email for documents); with a team, the
Staff list and who can open the Practice folder; AI and cloud tools
used and what they may see; incident response steps; retention and secure deletion;
annual review date. Say plainly that this is a starting outline, not a compliant plan by
itself.
