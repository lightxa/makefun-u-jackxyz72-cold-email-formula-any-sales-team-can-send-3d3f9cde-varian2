"""Cold email formula v2: price the problem in three lines, then a 1-2-3 breakup.

Structure differs from a trigger-plus-peer-proof pitch: the prospect's own
numbers do the persuading, the ask is a teardown they keep either way, and
the follow-up gives three numbered exits instead of another nudge.
"""
import os

ENTRY = """THE COST MATH FORMULA (fill every [ ])

SUBJECT (pick one):
1. [Name], quick math on [pain]?
2. [Company]'s [metric] leak
3. worth 12 minutes, [Name]?

Hi [Name] - saw [real fact: hiring 4 AEs / new site / your post on topic]. That stage usually means [manual task] eats the week.

Math: [people] x [hrs/wk] x [loaded $/hr] = [$ lost/wk]. E.g. 8 x 3 x $40 = $960/wk. [Product] removes that step inside [tool they use], so [outcome], no rip and replace.

Open to a 12-minute teardown of your [process] [day]? I bring your numbers, you keep them either way. Reply "send" for 3 times.

[Your name], [Product]
P.S. Not relevant? Reply "no" and I close the loop.

FOLLOW-UP (day 4, breakup):
[Name], closing my file Friday. Reply 1 if [pain] is no priority, 2 if timing is off (I check back [month]), 3 for the teardown. Any number works; then no more nudges.

RULES: 1 verified fact or don't send; body <75 words; plain text, no links/attachments in email one; never fake a thread or mutual contact.
"""


def main():
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    assert ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
