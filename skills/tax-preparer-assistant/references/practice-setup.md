# Practice setup (first run)

Run once per preparer, and again at the start of each season.

## 1. Ask, in one message

1. Your name, firm name, credentials, and the email clients should reply to.
2. Email and calendar: Gmail + Google Calendar, Outlook + Outlook Calendar, or neither
   (drafts shown for copy and paste).
3. Where to keep the **Practice folder**: Google Drive, OneDrive, or a local folder.
   This is the preparer's private space. It never goes inside a client's folder.
4. Tax year (default: the latest year in `structure/deadlines.json`).
5. Do you have a written information security plan (WISP)? The FTC Safeguards Rule
   expects paid preparers to keep one. If not, offer a one-page outline to start from
   (section 4) and record "In progress".
6. The date you want client documents by (default March 1).

Check the needed connectors are connected (Google Drive / Gmail / Google Calendar, or
Microsoft 365). If one is missing, say which and offer copy-and-paste for that step.
Never install anything.

## 2. Create the Practice folder

```
Tax Practice <year>/
  Client Roster <year>.xlsx          roster, dashboard, settings
  Templates/
    Engagement letter.md             from templates/engagement-letter.md
    Consent.md                       from templates/consent-7216.md
  Clients/
    C001 Patel/                      one per client: workpaper, unpacked zips, notes
```

Build `Client Roster <year>.xlsx` from `structure/roster.json` (see
`client-roster.md`) and fill the Settings sheet.

Copy the two legal templates into `Templates/` with the firm details filled in, and set
"Templates reviewed by counsel?" to No. Until it is Yes, every invite reminds the
preparer once: "Your engagement letter and consent templates haven't been marked as
reviewed."

## 3. Add calendar dates (if a calendar is connected)

From `structure/deadlines.json`, offer to add the season dates as all-day events on the
preparer's calendar, titled "Tax: <what>". Ask once; list them first. Skip any that
already exist with the same title and date.

## 4. WISP outline (only if asked)

A one-page outline with headings to fill in: responsible person; where client data is
stored (Practice folder, client folders, tax software, email); who has access; device
security (encryption, screen lock, updates, multi-factor sign-in); how client files are
shared (shared folders or portal, never plain email for documents); AI and cloud tools
used and what they may see; incident response steps; retention and secure deletion;
annual review date. Say plainly that this is a starting outline, not a compliant plan by
itself.
