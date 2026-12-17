import os

# Your Pillow Texts You at Midnight: 140 characters
# maximum, English, one text message.
#
# Tournament notes, from the comedy-writer and
# one-liner-tournament skills:
# - The pillow should text like a neglected partner,
#   so the line opens with the classic midnight
#   "u up?" and immediately becomes a grievance.
# - Specificity carries it: flipped fourteen times
#   and cried into one corner are things only the
#   pillow witnessed, which makes it a narrator
#   with evidence, not a random talking object.
# - The betrayal is choosing the phone, the pillow's
#   real rival for the last hour of every night.
# - "We need to talk" is the dreaded relationship
#   sentence, saved for last so the text ends on
#   the threat instead of the complaint.
# - Cut candidates about snoring and drool: gross
#   is easy, heartbroken furniture is fresher.

LINE = (
    "u up? you flipped me 14 times, cried into my corner, "
    "then chose your phone again. we need to talk."
)


# Revision: length checked under 140; lowercase kept
# throughout because a pillow would not capitalize
# a 2 AM grievance text.
# Second revision 2026-12-17: live bounty rechecked,
# fee $0, open; "14 times" specificity retained.
def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


main()
