# Invite email templates

Claude fills `{placeholders}` from the roster and Settings, shows the draft to the
preparer, and saves it as a draft in Gmail or Outlook (or shows it for copy and paste).
Never send without the preparer's approval. Never put an SSN, account number or amount
in an email. Attach the engagement letter and consent form when the preparer has them.

Pick **A** only when the preparer says the client uses Claude and the preparer wants
them to use the organizer plugin; **B** otherwise (it never mentions any plugin). When
unsure, ask the preparer. Don't add plugin names or links to B or to any other email.

For a **Canadian client** (the roster or Settings say Canada), template A names
**tax-intake-organizer-ca** (https://github.com/mtharshanan/tax-intake-organizer-ca)
instead of the US plugin, and step 3 says "each T4, T5, RRSP receipt and other slip"
instead of "each W-2, 1099 and other form".

---

## A. Client uses Claude

**Subject:** Your {tax_year} tax documents: a simple way to get organized

Hi {first_name},

It's time to start on your {tax_year} tax return. This year I'm using a free Claude
plugin that builds a personal checklist and organizer for you, so nothing gets missed.

**1. Sign and return two forms (attached)**
- Engagement letter: what I'll do and the fee.
- Consent form: lets me use your information to prepare your return, including with
  the software tools I use. Please read it before signing.

**2. Install the organizer (5 minutes)**
- In Claude, open the plugin directory and add **tax-intake-organizer-us**
  (https://github.com/mtharshanan/tax-intake-organizer-US).
- Say: "Build my {tax_year} tax organizer and set up a Tax-{tax_year} folder in
  {storage_hint}. My preparer is {preparer_name}, {share_email}."
- Claude asks a few questions, builds the organizer, and creates the folder.

**3. Add your documents as they arrive**
- Save each W-2, 1099 and other form into the folder Claude names on the checklist.
- Say "check my tax folder" any time to see what's still missing.

**4. When you're done, type: share with my preparer**
- Claude writes me a one-page summary of what's in and what's missing, and helps you
  share the Tax-{tax_year} folder with me ({share_email}). Editor access lets me
  leave a To-Do list for you, which Claude shows you whenever you check your folder.

Please try to have everything in by {docs_by}. If you'd rather not use Claude, reply and
I'll send you the organizer as an Excel file instead.

Thank you,
{signature}

---

## B. Client gets the Excel organizer

**Subject:** Your {tax_year} tax organizer

Hi {first_name},

It's time to start on your {tax_year} tax return. I've attached a tax organizer made for
you. It lists the documents I need and has a page for each part of your return.

**1. Sign and return the two attached forms** (engagement letter and consent form).

**2. Fill in the organizer.** Start with the Screening sheet, then fill in the yellow
cells on the sheets it points you to. Skip anything that doesn't apply.

**3. Gather your documents** using the Document Checklist sheet.

**4. Send everything to me** {return_method}. Please don't email documents that show your
full Social Security number or account numbers.

Please try to have everything in by {docs_by}.

Thank you,
{signature}

---

`{share_email}`: the Settings address clients share their folders with, if set (a firm
in team mode), otherwise the reply-to email. `{preparer_name}`: the preparer's name, or
in team mode the firm name, so the client deals with one firm whoever works on the
return.
`{storage_hint}`: the client's service (Google Drive, OneDrive, Dropbox, Box or iCloud
Drive) if the preparer knows, otherwise "Google Drive, OneDrive, Dropbox, or a folder on
your computer".
`{return_method}`: the preparer's secure upload, a shared folder link, or "as a zip file
through {secure_channel}". Prefer a shared folder or the preparer's portal over email.
