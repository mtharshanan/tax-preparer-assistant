# Inviting a client

## Steps

1. Find or add the client in the roster (`client-roster.md`).
2. Pick the template in `templates/invite-email.md`:
   - **A** if the client uses Claude or might.
   - **B** if the preparer wants to send an Excel organizer.
3. For **B**, build the organizer for the client:
   - If the `tax-intake-organizer-us` plugin is installed, use its skill to build a
     blank or lightly pre-filled organizer (name, filing status, state only).
   - If it isn't, say so and offer to: send template A only, or have the preparer
     attach their own organizer. Do not try to recreate the organizer from memory.
   - Save the file to `Clients/<id>/` in the Practice folder and attach it.
4. Attach the engagement letter and consent from `Templates/`, filled in for this
   client. If "Templates reviewed by counsel?" is No, remind the preparer once.
5. Fill the placeholders from the roster and Settings. Show the draft. Save it as a
   Gmail or Outlook draft with the attachments, or show it for copy and paste.
6. When the preparer says it was sent: Stage = Invited, Engagement = Sent,
   Consent = Sent, Next action = "Signed forms", Next due = 7 days out.

## Batch invites

"Invite all returning clients": list them first (name, email, template A or B) and ask
for one approval for the whole batch. Then create one draft per client. Never send in
bulk; drafts only.

## When forms come back

"The Patels signed": set Engagement = Signed, Consent = Signed with today's date (or the
date given), Consent expires = one year later unless the preparer gives another date,
May open documents? from the consent's checkbox, Stage = Collecting docs.

## Sharing

The client shares their Tax-<year> folder from their side (the organizer's "share with
my preparer" step, or from Drive/OneDrive). When the preparer says it arrived, record
the link, Folder shared on, and run a first crosscheck.
