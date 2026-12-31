# Invite email templates

Your assistant fills `{placeholders}` from the roster and Settings, shows the draft to the
preparer, and saves it as a draft in Gmail or Outlook (or shows it for copy and paste).
Never send without the preparer's approval. Never put an SSN, account number or amount
in an email. Attach the engagement letter and consent form when the preparer has them.

Pick **A** only when the preparer says the client uses an AI assistant and the preparer
wants them to use the tax organizer; **B** otherwise (it never mentions the organizer
or any AI tool). When unsure, ask the preparer. Before they pick A, tell them that it
names a free organizer by the same author as this skill. Don't add the organizer's name
or links to B or to any other email.

For a **Canadian client** (the roster or Settings say Canada), template A names
**tax-intake-organizer-ca** and **Tax Organizer & Document Checklist (Canada)** instead
of the US names, and step 3 says "each T4, T5, RRSP receipt and other slip" instead of
"each W-2, 1099 and other form".

---

## A. Client uses an AI assistant

**Subject:** Your {tax_year} tax documents: a simple way to get organized

Hi {first_name},

It's time to start on your {tax_year} tax return. This year I'm using a free tax
organizer that works in your AI assistant. It builds a personal checklist and organizer
for you, so nothing gets missed.

**1. Sign and return two forms (attached)**
- Engagement letter: what I'll do and the fee.
- Consent form: lets me use your information to prepare your return, including with
  the software tools I use. Please read it before signing.

**2. Add the organizer (5 minutes)**
- In Claude: open the plugin directory and add **tax-intake-organizer-us**.
- In ChatGPT, Codex, Cursor or another assistant: go to https://tax.canyontechs.ai and
  follow the steps to add the free **Tax Organizer & Document Checklist (US)**.
- Then say: "Build my {tax_year} tax organizer and set up a Tax-{tax_year} folder in
  {storage_hint}. My preparer is {preparer_name}, {share_email}."
- Your assistant asks a few questions, builds the organizer, and helps you set up the
  folder.

**3. Add your documents as they arrive**
- Save each W-2, 1099 and other form into the folder named on the checklist.
- Say "check my tax folder" any time to see what's still missing.

**4. When you're done, say: share with my preparer**
- Your assistant writes me a one-page summary of what's in and what's missing, and
  helps you share the Tax-{tax_year} folder with me ({share_email}). Editor access lets
  me leave a To-Do list for you, which your assistant shows you whenever you check your
  folder.

Please try to have everything in by {docs_by}. If you'd rather not use an AI assistant,
reply and I'll send you the organizer as an Excel file instead.

Thank you,
{signature}

---

