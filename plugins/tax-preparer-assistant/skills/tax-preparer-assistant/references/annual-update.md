# Annual update

Each year (October to November):

1. Copy `structure/deadlines.json` and change every date to the new season. Move dates
   that fall on a weekend or federal holiday (and Emancipation Day in DC for April) to
   the next business day. Check against the IRS tax calendar (Publication 509) and mark
   each `verified` once confirmed.
2. Review `structure/review-rules.json`: update `tax_year`, refresh every rule marked
   `verify` against the new year's law, add rules for new provisions, and retire
   expired ones (keep the id unused).
3. Check `references/file-contract.md` still matches the current organizer release.
   If the organizer changed a sheet name, defined name or column, bump the contract
   version in both repositories.
4. Review `structure/email-intake.json`: new or renamed US and Canadian slips, and any
   keyword that misfiled something last season.
5. Review `structure/bank-statements.json`: check every Schedule C, Schedule E,
   T2125 and T776 line against the new forms and update `lines_verified_for`, and the
   1099-NEC and 1099-K thresholds in `flag_rules`.
6. Re-read the legal templates for law changes and ask the preparer to have them
   reviewed again.
7. Bump the plugin version in `plugins/tax-preparer-assistant/.claude-plugin/plugin.json`, then rebuild the Agensi package (`python3 dev/build_agensi.py`).
