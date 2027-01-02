# Tax Preparer Assistant for Agensi

The same tax preparer skill as the Claude plugin, packaged for the
[Agensi](https://www.agensi.io) marketplace. Preparers connect their AI assistant
(Claude, ChatGPT, Codex, Cursor and others) to Agensi once, and the skill loads from
there in its latest version. Agensi doesn't reach the Gemini app or Microsoft 365
Copilot.

This folder is separate from the Claude plugin. Nothing here is read by the Claude plugin
directory, which only reads `plugins/tax-preparer-assistant/`.

## What's in this folder, and what's shared

| Where | What |
|---|---|
| `agensi/skill/SKILL.md` | Instructions for any assistant: ground rules, commands, where each file fits |
| `agensi/skill/references/assistant-differences.md` | How to match each step to what the assistant can do (run code, reach files, cloud storage, mail or calendar), and the manual steps when it can't |
| `agensi/overrides/` | Agensi-only versions of plugin files. Today only `templates/consent-7216.md`, because the Agensi copy writes out the TIGTA complaints email address, which the plugin directory doesn't accept in plugin files (the plugin has a placeholder instead). Everything else comes from the plugin |
| `agensi/edition.json` | The Agensi version number (its own; 0.9.1 at the time of writing) and a fingerprint of each plugin file an override was made from. When one of those plugin files changes, the build stops until the change is merged into the override |
| `agensi/invite-email-head.md` | Replaces the part of `templates/invite-email.md` before template B: template A says "your AI assistant" and names both places to get the organizer (Claude plugin directory, https://tax.canyontechs.ai) |
| `plugins/tax-preparer-assistant/skills/tax-preparer-assistant/references/`, `structure/`, `templates/` | Shared with the Claude plugin |

In the copied text, "Claude" becomes "your assistant", after a few rewordings listed in
`FIXES` in `dev/build_agensi.py` (follow-up emails, invite steps, setup). If one of those
sentences changes in the plugin, the build stops and names it, so the Agensi wording
gets updated too.

## Build the package

```
python3 dev/build_agensi.py
```

This writes `dist/tax-preparer-assistant-agensi-<version>.zip`. Its main folder,
`tax-preparer-assistant/`, holds `SKILL.md`. `--check` runs the checks only. The checks
follow Agensi's packaging rules (agensi.io/docs/packaging): `name` in the front matter,
text files only, no scripts, at most 200 files besides `SKILL.md` and 6 million
characters, 50 MB. They also check that no email template or data file names one
assistant, apart from template A's "In Claude" line.

## List it on Agensi

1. Sign in at agensi.io > Creator Studio > new listing.
2. Upload the `.zip`. Agensi finds `SKILL.md` and fills in the name, summary, version
   and tags from its front matter.
3. Fill in the listing:
   - **Title:** Tax Preparer Assistant (US & Canada)
   - **Category:** Finance & Accounting
   - **Price:** see "Pricing" below
   - **Services:** Gmail, Outlook, Google Drive, OneDrive, Google Calendar (all optional)
   - **Description:** the text below. Agensi doesn't allow links to other sites in a
     listing, so it has none.
4. Submit. Every new listing gets Agensi's security scan and a review by a person.
5. Before announcing it, test it: connect Claude (or ChatGPT) to Agensi, say "set up my
   practice", add a sample client, and run "check the Sample household" on a test
   client folder. Check that the assistant reads `structure/roster.json` and
   `structure/review-rules.json` rather than making up columns or rules.

To update it, rebuild the `.zip` and upload it as a new version of the same listing
(Creator Studio > Skills > edit > upload new zip, with a changelog).

## Pricing

Agensi allows free, one-time (from $1) and subscription (from $5 a month, optional
yearly plan at up to 50% off, which must stay available for 12 months) pricing. A free
listing can later become paid; people who used it free must then buy it to keep using
it. Every paid skill carries Agensi's money-back guarantee if it doesn't work as
described. The Claude plugin in this repository stays free and MIT licensed either way.

### Listing description

> Run tax season for all your clients from your AI assistant. Built for solo preparers
> and small firms in the US and Canada.
>
> - **Client roster** in Excel: each client's shared folder (Google Drive, OneDrive,
>   Dropbox, Box, iCloud Drive or a local folder), stage, what you're waiting on, next
>   action and due date, plus a "who's stuck?" dashboard.
> - **Invites and follow-ups** drafted for you in Gmail or Outlook (or shown to copy):
>   invite with engagement letter and consent, nudges, consent reminders, "folder not
>   shared yet". Nothing is ever sent without you.
> - **Clients find their organizer through you**: each invite comes with a ready-made
>   Excel organizer, or with the steps to add the free taxpayer organizer skill (same
>   author) to the client's own AI assistant.
> - **Consent tracking** with hard gates: no document review before the client signs,
>   and no "e-filed" before the signed Form 8879 (US) or T183 (Canada) is logged.
> - **Email intake**: finds documents clients email you, from every address the
>   household uses, and files each attachment into the client's folder by form type
>   (W-2, 1099, T4, T5, T3, T2202 and more), skipping resent duplicates. You approve
>   every batch.
> - **Sort files (optional)**: when a client sends everything loose or in the wrong
>   folders, get one list of proposed moves and, separately, clearer names. It asks you
>   about unclear names, changes nothing until you approve, never deletes a file, and can
>   put everything back. If the client's folder can't be changed, it sorts a copy.
> - **Client review**: crosschecks the client's organizer and folder, lists what's
>   received and missing, flags due-diligence items, crypto, foreign accounts, K-1s and
>   other concerns, and notes opportunities to check. Writes a private workpaper for
>   you, a Questions from Preparer sheet and a plain To-Do file for the client.
> - **Small firms**: staff list, client assignment, "show my clients", a change log and
>   optional second-person review before a return goes to the client.
> - **E-file and extension tracking**: record transmitted, accepted and rejected
>   returns (or paste the acknowledgement) and extensions filed and approved. Rejected
>   returns are flagged red until they're fixed.
>
> Works with clients who use a free AI tax organizer, an Excel organizer you send, or
> nothing at all. To build Excel organizers for clients yourself, also add the free
> Tax Organizer & Document Checklist skill (US or Canada) here on Agensi. Privacy first: documents are matched by file name, opened only with
> the client's consent, and only to identify the form; last 4 digits of an SSN or SIN
> at most; no account numbers or passwords in any file or email.
>
> It organizes and reviews; it doesn't prepare or e-file returns, compute tax, or give
> tax advice. Your tax software and judgment do that. Sample engagement letter and
> consent are optional starting points; you're responsible for the forms you send.
>
> Works best in an assistant that can run code (to build Excel files) and reach your
> files, mailbox and cloud storage. In a chat-only assistant you attach the roster
> each time and get the updated copy back.
>
> Preview for the 2026 tax year (returns filed in 2027). Questions and problems:
> contact me through Agensi; I reply on a best-effort basis, usually within a few business days.
>
> Disclosure: the optional "client uses an AI assistant" invite names the free tax
> organizer by the same author. No other email or file this skill writes mentions it.

### Changelog for 0.9.1

> - One live file: the roster, workpapers, client organizer and to-do file are each updated
>   in place, so links and sharing stay. An Excel file in Google Drive opens in Google
>   Sheets without converting it.
> - If your assistant can't update a file in Drive, it gives you a short list or an updated
>   file to upload as a new version. It never makes a second copy.
> - Sorting a client's files waits until the planned moves are saved in the workpaper.
> - The steps for clients to add the free organizer now point to one web page for every
>   assistant.
