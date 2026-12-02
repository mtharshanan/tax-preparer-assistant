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
"share with my preparer", or share it with {preparer_email} directly from
{storage_hint}. If sharing is a hassle, I can send you an Excel organizer instead.

{signature}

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

Placeholders: `{n}` open To-Do rows; `{is_are}` "is" or "are" to match; `{earliest_due}`
the earliest Due among them; `{folder_link_sentence}` " (link: <folder link>)" when the
roster has a shareable link, else empty; `{sent_on}` the date the forms were sent;
`{review_location}` the subfolder holding the draft; `{signing_instructions}` how the
preparer collects signatures (e-signature link or "print, sign and add a photo to the
folder"); `{and_state}` " and <state>" when a state return was filed; `{accepted_on}`
acceptance date; `{refund_or_balance_sentence}` and `{estimates_sentence}` one plain
sentence each, written by the preparer, or left out. Leave out any sentence whose
placeholder has no value rather than sending a blank.
