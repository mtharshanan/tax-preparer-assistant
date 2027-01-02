# Client workpaper

`Workpaper <year> - <Client ID> <Household>.xlsx` in `Clients/<Client ID> <Household>/`
of the Practice folder. Layout: `structure/workpaper.json`. **Preparer only.** Never
put it in, or link it from, the client's folder.

Build it with the `xlsx` skill when the client is added (`references/client-roster`).
If it is missing when the client is reviewed (a client added before v0.5.7, or a failed
save), build it then:

- One sheet per `sheets` entry, in order. `rows` sheets: label in A, value in B.
  `columns` sheets: a header row and a table with 20 blank rows, filter on.
- Status columns get data validation from the choices in their header's parentheses.
- Yellow input style for preparer-typed cells (Prior Year, Preparer decision,
  initials). Formulas green.
- Prior Year "Seen this year?" = a COUNTIF of the payer name in the Documents sheet's
  File name and Note columns, shown Yes / No.
- Summary links to each sheet.

**File Moves** is added the first time the client's files are sorted
(`references/sort-files`). Never delete its rows: undo needs them.

**Team mode.** The Summary gets the `team_rows` (Assigned to, Prepared by, Reviewer,
Review status, Reviewed by / on), and the Firm Review sheet is added the first time the
client is sent to review (`references/team`, section 7). Colleagues may have the workpaper open:
check for a newer copy before saving (`references/team`, section 5). Later changes go into
the same file, never a second workpaper.

Keep it small: findings and decisions, not copies of client documents. No full SSNs,
account numbers, or amounts copied from documents. Prior Year figures are typed by the
preparer from their own software.

**Prior-year PDFs.** Claude reads last year's return only when Settings
"Read prior-year return PDFs" = Yes **and** the client's consent covers it (May open
documents? = Yes). Then it fills the Prior Year sheet, shows the preparer every value
for confirmation, and records "from PDF, confirmed <date>". Otherwise it leaves the
sheet for the preparer.

**Next year.** At the start of next season, the Prior Year sheet for the new workpaper
is pre-filled from this year's final figures the preparer enters after filing
(Post-filing step), so each client's summary is typed only once.
