# Follow-up email templates

All drafts for the preparer to approve. Short. No amounts, SSNs, account numbers or
document details in the email body; point the client to the folder instead.

## Nudge: open items

**Subject:** {n} item(s) left for your {tax_year} return

Hi {first_name},

Thanks for what you've sent so far. There {is_are} {n} item(s) left before I can finish
your return. They're listed in **00 TO-DO from your preparer** at the top of your
Tax-{tax_year} folder{folder_link_sentence}.

The earliest is due {earliest_due}. Reply if anything is unclear. If you use Claude,
"check my tax folder" shows you the list, and "share with my preparer" tells me when
you're done.

{signature}

## Consent reminder

**Subject:** Two forms to sign for your {tax_year} return

Hi {first_name},

A quick reminder to sign and return the engagement letter and consent form I sent on
{sent_on}. I can't start reviewing your documents until I have them.

{signature}

## Folder not shared yet

**Subject:** Sharing your Tax-{tax_year} folder

Hi {first_name},

I haven't received access to your Tax-{tax_year} folder yet. In Claude you can say
"share with my preparer", or share it with {share_email} directly from
{storage_hint}. If sharing is a hassle, I can send you an Excel organizer instead.

{signature}

## Documents filed in your folder

For clients who email their documents (`references/email-intake`). For documents
that came by WhatsApp, write "you sent" instead of "you emailed".

**Subject:** Your {tax_year} tax documents are in one folder

Hi {first_name},

Thanks for sending your documents. I've saved the {doc_count} you emailed{date_range}
into a shared Tax-{tax_year} folder, sorted by type:

{folder_link}

{access_sentence} Email works too, but adding documents to the folder is safer than
email and keeps everything in one place. {duplicate_sentence}

{signature}

## WhatsApp reply

For clients who send documents by WhatsApp (`references/whatsapp-intake`). A short
text the preparer pastes into the chat; Claude never sends it. Only the count and the
link, never document names, payers or amounts.

Thanks {first_name}, I've saved the {doc_count} documents you sent into your Tax-{tax_year}
folder: {folder_link}
{resend_sentence}Next time you can add them to that folder directly; it's safer than chat
for tax documents.

`{resend_sentence}`: blank, or "Could you resend the {n} that didn't come through? " for
files missing from the export.

## Ready for your review

**Subject:** Your {tax_year} return is ready to review

Hi {first_name},

Your return is ready. I've put the draft in your Tax-{tax_year} folder
({review_location}). Please look it over, and if it looks right, sign Form 8879 so I can
file it electronically. {signing_instructions}

{signature}

## Filed and accepted

**Subject:** Your {tax_year} return was accepted

Hi {first_name},

Good news: the IRS{and_state} accepted your {tax_year} return on {accepted_on}.
{refund_or_balance_sentence} I've put your final copy in your Tax-{tax_year} folder.
{estimates_sentence}

{signature}

---

Placeholders: `{share_email}` as in `templates/invite-email` (the firm's share address in team
mode, else the reply-to email); `{n}` open To-Do rows; `{is_are}` "is" or "are" to match; `{earliest_due}`
the earliest Due among them; `{folder_link_sentence}` " (link: <folder link>)" when the
roster has a shareable link, else empty; `{sent_on}` the date the forms were sent;
`{review_location}` the subfolder holding the draft; `{signing_instructions}` how the
preparer collects signatures (e-signature link or "print, sign and add a photo to the
folder"); `{and_state}` " and <state>" when a state return was filed; `{accepted_on}`
acceptance date; `{refund_or_balance_sentence}` and `{estimates_sentence}` one plain
sentence each, written by the preparer, or left out. `{doc_count}` "3 documents"; `{date_range}` " between Feb 21 and Mar 3", or empty;
`{folder_link}` the shared folder's link; `{access_sentence}` "You can open it and add
anything else there." for editor access, or "You can open it any time." for viewer
access; `{duplicate_sentence}` "Anything you send twice is noticed, so don't worry about
resending." or empty. Never list document names, payers or amounts in this email.
Leave out any sentence whose
placeholder has no value rather than sending a blank.
