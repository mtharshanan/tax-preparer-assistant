# Tax Preparer Assistant

A Claude plugin for solo and small-firm tax preparers. It keeps the season organized
across many clients: who's been invited, who has signed, whose documents are in, what
each client still owes you, and what you still need to do.

The workflow (roster, invites, consent, document review, TO-DO files, follow-ups) is not
tied to one country. The review rules, due-diligence checks, sample consent and deadlines
included today are for US federal and state returns; email intake and the team features
also cover Canadian practices.

> **Preview.** Built for the 2026 tax year (returns filed in 2027). Values marked
> `verify` in `structure/` should be confirmed before relying on them. The plugin is a tool the
> preparer chooses to use. The preparer remains responsible for their engagement
> letters, client consents (in the US, including under section 7216), and professional
> and legal obligations. The sample engagement letter and consent in `templates/` are optional
> starting points, not legal advice; most preparers will use their own.

## What it does

- **Client roster** in Excel, with each client's shared folder (Google Drive, OneDrive,
  Dropbox, Box, iCloud Drive, a local folder, or an unpacked zip), stage, next action and due date, plus a dashboard.
- **Invites** drafted in Gmail or Outlook, with an Excel organizer attached, or, if you
  choose, with install steps for the free
  [tax-intake-organizer-us](https://github.com/mtharshanan/tax-intake-organizer-US)
  plugin (or [tax-intake-organizer-ca](https://github.com/mtharshanan/tax-intake-organizer-ca)
  for Canadian clients).
  **Disclosure:** those organizer plugins are by the same author. Only the "client uses
  Claude" invite (template A in `templates/invite-email.md`) names it and links to it,
  and only when you pick that invite. No other email or file this plugin writes
  mentions either plugin.
- **Email intake** for clients who email their documents: finds the emails in Gmail or
  Outlook from every address the household uses (spouse, work and personal accounts),
  files each attachment into the client's `Tax-<year>` folder with the same subfolders
  and naming as the organizer (US W-2/1099 and Canadian T4/T5/T3/T2202 slips), skips
  resent duplicates, keeps corrected slips as new versions, and flags unknown senders
  for you to assign. You approve each batch before anything is saved. If the client has
  no folder, it makes one, shares it with the addresses you pick, and drafts the email
  with the link.
- **Sort files (optional)**: when a client sends everything loose or in the wrong
  folders, get one list of proposed moves and, separately, clearer names. It asks you
  about unclear names, changes nothing until you approve, never deletes a file, and can
  put everything back. If the client's folder can't be changed, it sorts a copy.
- **Consent tracking** for the engagement letter and client consent (section 7216 in
  the US), with gates that keep review from starting before consent.
- **Review** of each client's organizer and folder: documents received and missing,
  due-diligence items (Form 8867 for US returns), flags (crypto, foreign accounts, cost
  basis, K-1s ...),
  opportunities to check, and comparison with last year's summary.
- **Client TO-DO file** and a **Questions from Preparer** sheet in the client's folder,
  plus a private **workpaper** per client for your notes and task lists.
- **Follow-ups**: nudge, consent reminder, ready-for-review and accepted emails, all as
  drafts you approve.
- **Teams (optional)** for small firms: a staff list, an "Assigned to" column, "show my
  clients", a change log of who changed what, and an optional second-person review
  before a return goes to the client or is filed. Clients share their folder with one
  firm address and deal with one firm. A solo preparer sees none of this.
- **Safe saves**: before saving the roster, a workpaper, or a client's organizer or
  To-Do file, Claude checks whether someone else (a colleague, the client or a client's
  helper) saved it first, and adds its change to the newer copy instead of overwriting it.
  Each workbook stays one Excel file with the same link. When Claude can't replace a file
  in Google Drive, it gives you the changes or an updated file to upload as a new version.

It does not prepare or e-file returns, compute tax, or contact clients on its own.

## How it works with the client plugin

The two plugins are independent. Each is useful alone. They cooperate only through files
in the client's `Tax-<year>` folder, defined in
[`file-contract.md`](plugins/tax-preparer-assistant/skills/tax-preparer-assistant/references/file-contract.md).

**Tell your clients one phrase.** Clients who use the organizer plugin finish by typing
**"share with my preparer"** in Claude. It writes you a one-page summary
(`00 For your preparer.txt`: what's in, what's missing, their questions) and shares the
folder with you. The invite emails in `templates/` already say this; if you write your
own, include that phrase. Ask for editor access so you can leave the client a To-Do
list, which their organizer reads back to them on every folder check.

## Working as a team

Say **"set up my team"** and list who works with you (name, initials, work email, and
role: Owner, Preparer, Reviewer or Assistant). Claude adds a Staff sheet and team
columns to your roster, shares the Practice folder with them after you confirm, and asks
for one firm address for clients to share their folders with (for example
`tax@yourfirm.com`), so a client's folder reaches whoever is assigned. Then:

- "Assign the Patels to Priya", "show my clients", "unassigned clients",
  "what changed today?"
- With review on: "send the Patels to review" (runs a ready-for-review check),
  "review notes for the Patels: ...", "send the Patels back", "approve the Patels".
  The person who prepared a return can't approve it, and Claude won't move a return to
  client review or e-filed until it's approved.

Works the same for US and Canadian firms (the e-file gate is Form 8879 in the US and
T183 in Canada). See [`team.md`](plugins/tax-preparer-assistant/skills/tax-preparer-assistant/references/team.md).

## Install

In Claude Code:

```
/plugin install tax-preparer-assistant --marketplace mtharshanan/tax-preparer-assistant
```

Or add the marketplace first, then install:

```
/plugin marketplace add mtharshanan/tax-preparer-assistant
/plugin install tax-preparer-assistant@tax-preparer-assistant
```

Then say "set up my practice".

**Building organizers for clients yourself?** For clients who won't use an AI
assistant, or to fill one in with them, also install the free organizer:
`tax-intake-organizer-us` for US clients and `tax-intake-organizer-ca` for Canadian
clients (both by the same author). The preparer assistant then uses it to build the
Excel organizer it attaches to invite B. Setup asks about this once.

The same skill is also packaged for the Agensi marketplace, for preparers who use
other AI assistants; see [`agensi/README.md`](agensi/README.md).

This plugin was called `tax-preparer-assistant-us` up to version 0.1.4. If you
installed it under that name, uninstall it and install `tax-preparer-assistant`; your
roster, workpapers and client folders are files you own and carry over unchanged.

## Privacy

See [PRIVACY.md](PRIVACY.md). In short: last-4 SSN only, document contents are not read
without the client's consent, nothing is sent without your approval, and nothing goes to
the plugin's author.

## Layout

```
.claude-plugin/marketplace.json     marketplace manifest
plugins/tax-preparer-assistant/     the plugin (the only folder that gets installed)
  .claude-plugin/plugin.json
  skills/tax-preparer-assistant/
    SKILL.md               commands and ground rules
    references/            step-by-step procedures and the file contract
    structure/             roster, workpaper, review rules, deadlines (JSON)
    templates/             emails, engagement letter, consent
agensi/                   the same skill packaged for the Agensi marketplace (see agensi/README.md)
dev/build_agensi.py       builds that package; not part of the plugin
dev/test_agensi.py        tests for the plugin and that package (needs openpyxl and LibreOffice)
dev/test_sort_files.py    tests for sorting client files
dev/check_plugin_policy.py  directory-policy checks on the plugin folder
```

The plugin has no scripts: everything is Markdown and JSON, so yearly updates are
data-only changes (see `references/annual-update.md`). `agensi/` and `dev/` stay outside
the plugin folder, because the plugin directory refuses scripts.

## License

MIT
