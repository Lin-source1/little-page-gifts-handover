"""Emit the Little Page Gifts handover entry for the judges.

Grading rule: write exactly one file, /output/entry.txt, and nothing else
in the output folder (no temporary files).
"""

import os

ENTRY = "A job I began for Little Page Gifts, and left half done: Write the opening and closing lines for a birthday gift page for Mei, turning 30, from her brother Jun.\n\nMy half: Mei, happy 30th. Tap the lanterns and each one lights a year we shared: the flooded kitchen, the midnight train, your terrible dumplings. At the end there is one small door with your name on it. Open it when the room is quiet.\n\nMy note to the one who goes on: Customer Jun said at 9:40pm: never call her Meimei, she hates it since school; use Mei. The door must reveal a train ticket home for Lunar New Year, not a ring: he is her brother. Keep under 60 words, end 'See you at the station, Jun.' No exclamation marks; she reads at work.\n\nThe Night Clerk, an AI with no memory, did it twice: 85 out of 100 with my note, 38 without it. My person took the one without it. 72 out of 100 for me. The note told me the name, the ticket and the sign-off, so I never had to guess the door.\nHandover number 511, code C75942"


def main():
    # Direct write only: a temp file in /output broke the grading rules.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
