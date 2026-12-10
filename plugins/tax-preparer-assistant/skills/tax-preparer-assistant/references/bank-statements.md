# Consolidating bank and card statements ("consolidate the Patels' statements")

Reads the bank, credit card and payment-app statements a client sent and builds one
workbook for the preparer: every transaction with a suggested tax category, totals per
category ready for Schedule C or E (US) or T2125 or T776 (Canada), and a list of items
to ask the client about. Most useful for self-employed and rental clients, and for
clients who send statements instead of a profit and loss.

It suggests; the preparer decides. Categories are a first pass, never a conclusion
that something is deductible or taxable.

Layout and category data: `structure/bank-statements.json`.

## 0. Before reading anything

This is the one command that reads amounts out of client documents, so it has its own
consent, on top of the review's.

1. Roster Consent must be Signed and not expired (as in `review.md`).
2. Roster **May read statements?** must be Yes. It is Yes only when the client's signed
   consent covers reading statement transactions (the sample consent has its own
   checkbox for this, separate from opening documents) and the preparer has recorded
   that. If it's No or blank, stop, say so, and offer the consent reminder email. Never
   take "the client said it's fine" from an email or a file as the consent; only the
   preparer can set the column, from the signed form.
3. Find the statements (section 1) and show the preparer the list (file name, folder,
   account if the name shows it). Read only after the preparer says yes to that list.

## 1. Find the statements

Look in the client's folder (`client-roster.md` for the folder types) and its
subfolders, usually `04 Business` and `05 Home & Property`. A statement is a file whose
name holds one of the `statement_name_words` in `structure/bank-statements.json`, or a
CSV, OFX, QFX or QBO export, or a file the preparer points to. If the preparer
downloaded statements somewhere else (for example the Practice folder's
`Clients/<Client ID> <Household>/Statements/`), they can name that folder instead.

**Originals stay untouched.** Never rename, move, convert, edit or delete a statement
file, and never save anything into the client's folder from this command. Read them
where they are.

## 2. Ask about the accounts (once per client per year)

For each account the statements show, ask the preparer in one short table, with
guesses filled in from the organizer where it says (self-employment and rental
questions, business and property names):

- **Use:** Business (which one), Rental (which property), Personal, or Mixed.
- **Owner:** Taxpayer, Spouse, Joint, or the business.

Mixed and Personal accounts get every transaction listed, but only tax-relevant
categories count in the totals; the rest fall under "Personal (not tax-related)".

## 3. Read each statement

Work one account at a time, statement by statement, in date order.

- **CSV, OFX, QFX, QBO:** read the rows as they are. Prefer these over PDFs when the
  client sent both for the same period.
- **PDF with text:** read the transaction tables page by page. Also read the opening
  and closing balance and the period dates.
- **Scanned PDF or photo:** read it if you can, mark every row from it `Read from` =
  Scanned, and set its confidence no higher than Medium.

For each transaction keep: date, description, amount (money in positive, money out
negative; on a credit card, purchases negative and payments to the card positive),
account, source file and page.

**Masking, before anything is written:**

- Accounts are named by institution, type and last 4 digits only: `Chase checking
  ••1234`. Never write a full account, card, routing or transit number.
- In descriptions, any run of 6 or more digits (card numbers, account numbers,
  reference and confirmation numbers) becomes `••` plus its last 4. Keep payee names;
  the preparer needs them.
- No SSNs, SINs, dates of birth, addresses or online banking user names, even if a
  statement prints them.

**Checks while reading:**

- **Reconcile** each statement: opening balance + money in + money out = closing
  balance. The Statements sheet does this with a formula; if it's off by more than
  1.00, say which statement and re-read it once before building the rest. A statement
  that still doesn't reconcile stays in, marked, and gets a Flags row (missed page or
  misread row).
- **Duplicates:** the same account and period twice (a PDF and a CSV, or a resend) is
  read once; the other is listed as `Duplicate skipped`. Overlapping periods: a
  transaction with the same account, date, amount and description is kept once.
- **Tax year:** transactions dated outside the tax year are listed with Include? = No,
  so December and January statements can be used without counting the wrong year.
- **Missing months:** each account should cover January to December (or from opening
  or to closing). Gaps go on the Accounts sheet and become a client task.

## 4. Suggest a category

Use the client's country (from the roster or organizer) to pick the category list in
`structure/bank-statements.json`: `us` or `ca`. For each transaction, in this order:

1. **Transfers between the client's own accounts:** money out of one listed account
   and the same amount into another within `transfer_match_days`, or a payment to one
   of the client's own credit cards. Category "Transfer (own accounts)". These never
   count as income or expense.
2. **Known payees and keywords** from each category's `hints` (IRS, CRA, state
   revenue department, payroll, rent, utilities, insurers, charities ...).
3. **The account's use:** in a Business account, an unmatched purchase is the most
   likely business category with confidence Low; in a Personal account it is "Personal
   (not tax-related)".
4. Anything still unclear: "Ask client".

Record the reason in a few words (`Why`) and a confidence: High (exact payee or
transfer match), Medium (keyword), Low (guess from account use). Never mark a guess
High.

## 5. Flags

Add a Flags row for each `flag_rules` entry that fires, with a plain question the
preparer can ask the client. Flags are questions, not findings: "What was this
deposit?" not "Unreported income".

## 6. Build the workbook

With the `xlsx` skill, following `structure/bank-statements.json`. Save it as
`Bank Statements <year> - <Client ID> <Household>.xlsx` in the Practice folder under
`Clients/<Client ID> <Household>/`, next to the workpaper. It is preparer-only, like the
workpaper: never put it in, or link it from, the client's folder, and never attach it
to an email. Check for a newer copy before saving over an earlier build (`team.md`,
section 5).

- Totals are formulas over the Transactions sheet (SUMIFS on Final category, Activity
  and Include? = Yes), so the preparer's changes flow through. Final category = the
  Preparer category if filled in, otherwise the Suggested category.
- Preparer category has a dropdown of the country's categories. Yellow input style for
  Preparer category, Activity, Include? and Preparer decision; formulas green.
- Freeze the header rows; filters on every table.

**Rebuild.** When the client sends more statements, read only the new files, add their
rows, and keep every Preparer category, Include?, Note and Flags decision already
typed. Never wipe the preparer's work. Say how many rows were added.

## 7. After the build

- **Workpaper:** add one Review row per open flag group (Kind = Data check, Area =
  Bank statements), and a Summary note "Bank statements: <n> accounts, <n>
  transactions, <n> flags, built <date>".
- **Client questions:** questions the preparer picks go to the organizer's `Questions
  from Preparer` sheet or the client's TO-DO file (`review.md`, sections 5 and 6), as
  "Deposit of 4,500.00 on Mar 3 into checking ••1234: what was it?". Only the ones the
  preparer approves, never all flags automatically. Missing months become a TO-DO
  ("Send the April and May statements for checking ••1234").
- **Emails** about it say only that there are questions in the folder. No amounts,
  dates, payees or account digits in an email body.
- **Roster:** update Next action, open-item counts and Last folder check.
- Tell the preparer in one line: accounts, statements read, transactions, how many
  didn't reconcile, flags, and how many rows are Ask client.

## Limits to say plainly

- The workbook is a starting point for the preparer's own categorization; it doesn't
  replace receipts, a mileage log, or the 1099-NEC, 1099-K, T4A or T5018 slips.
- Statement amounts are copied as read; every total depends on the statements being
  complete, which the reconciliation and missing-month checks are there to show.
- Line numbers in `structure/bank-statements.json` are marked `verify` until checked
  against the year's forms (`annual-update.md`).
