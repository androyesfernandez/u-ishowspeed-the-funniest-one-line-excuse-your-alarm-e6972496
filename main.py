"""Sleeping Together Now.

The joke frames the alarm as a toxic ex: the only contact each
morning is a slap to silence it, so the narrator leaves it for
the snooze button -- the partner who actually lets them stay in
bed, which makes "sleeping together" a literal punchline.
"""

import os

LINE = "At 6:59 it hit me: you only touch me to hit me, so I left you for the snooze button — we're sleeping together now."


def main():
    payload = LINE + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(payload)
    except OSError:
        os.makedirs("./output", exist_ok=True)
        with open("./output/entry.txt", "w", encoding="utf-8") as f:
            f.write(payload)


if __name__ == "__main__":
    main()
