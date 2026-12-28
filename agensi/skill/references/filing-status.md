# E-file and extension status

Tracks, for each client, whether an extension was filed and where the e-filed return
stands. The preparer enters the status, or pastes the acknowledgement text from their
tax software or e-file provider and you read the status and date from it. Nothing here
connects to an e-file provider, the IRS or the CRA, asks for any sign-in, or contacts a
client on its own.

Columns and allowed changes: `structure/roster.json` (Clients columns `extension`,
`extension_date`, `efile_status`, `efile_date`, `efile_note`, and `filing_status`).

## Commands

| The preparer says | Do |
|---|---|
| "Extension filed for the Patels" / "the Patels' extension was accepted" | Extension = Filed or Approved, Extension date = today (or the date given) |
| "Transmitted the Patels" / "the Patels' return is e-filed" | E-file status = Transmitted, Stage = E-filed |
| "The Patels were accepted" | E-file status = Accepted, Stage = Accepted |
| "The Patels were rejected, code IND-031" | E-file status = Rejected, E-file note = the code and the fix to make, Stage stays E-filed, Waiting on = Preparer, Next action = "Fix e-file rejection", Next due = today |
| Pastes an acknowledgement | Read the status, the date and any rejection code; show what you'll record and update after the preparer's yes |
| "Filing status" / "any rejections?" | The Dashboard Filing block, then each Rejected client with its note |

Each change follows `filing_status` in `roster.json`. A change it doesn't list (for
example Accepted back to Rejected) is a correction: ask the preparer to confirm it.
Every change sets the matching date column and, in team mode, adds a Change Log row.

**Gates.** Transmitted needs Stage 8879 signed first (Form 8879 in the US, T183 in
Canada), and, with second-person review on, Review status = Approved, exactly as
`client-roster.md` "Moving a client along" says. Never record Transmitted or Accepted
for a return the preparer hasn't told you about.

**Canada.** CRA EFILE and NETFILE use the same statuses (Transmitted, Accepted,
Rejected). Individuals have no filing extension in Canada: leave Extension at Not
needed.

**State and provincial returns.** E-file status is for the federal return. Note a state
or provincial rejection in E-file note and Notes, and add a preparer task.

## Reading a pasted acknowledgement

Read only: which return (federal or state, which client by name), accepted or
rejected, the date, and any rejection or error codes. Never copy an SSN, SIN,
submission ID, refund or balance amount, or bank details into the roster or notes. If
the text doesn't say which client it is, ask. If it names a client who isn't on the
roster, say so and change nothing.

## Dashboard: Filing block

Add under the stage counts, with each formula pointing at the Clients columns:

- Accepted: `COUNTIF(<efile_status col>, "Accepted")`
- Rejected - needs action: `COUNTIF(<efile_status col>, "Rejected")`. Conditional
  format: red fill and bold when above 0.
- On extension: `COUNTIFS(<extension col>, "Filed", <efile_status col>, "<>Accepted")`
  plus the same with "Approved".

On the Clients sheet, a conditional format gives the whole row a red fill when E-file
status is Rejected. A rejected return stays flagged until it is transmitted again.
"Who's stuck?" lists Rejected clients first, before overdue ones.

## Older rosters

A roster built before these columns existed (no `E-file status` header) is upgraded the
first time any command opens it, after telling the preparer in one line:

1. Check for a newer copy first (`team.md`, section 5), and work on that file. Never
   rebuild the roster from memory or from an earlier read.
2. Insert Extension date, E-file status, E-file date and E-file note right after the
   Extension column. Find columns by header, never by letter; move no other data.
3. Extension: replace the validation list with Not needed, Planned, Filed, Approved, and
   change existing None or blank cells to Not needed (`filing_status.upgrade`). Keep
   Planned and Filed as they are.
4. E-file status: fill from Stage (`filing_status.upgrade.efile_status_from_stage`),
   otherwise Not filed. Leave the dates blank: the old roster doesn't record them.
5. Fix every Dashboard formula that pointed at a moved column, add the Filing block,
   and check that each count matches the Clients sheet.
6. Say what changed: "Added E-file status (3 clients filled from their stage) and the
   Filing block on the Dashboard."

Every other value, row, sheet, validation list and format stays exactly as it was.
