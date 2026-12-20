"""Write a toddler's one-line bedtime negotiation to entry.txt.

At most 120 characters, in a real toddler's voice: not tired,
just practicing blinking, and one more story is pure supervision.
"""

import os

LINE = (
    "I'm not tired, my eyes are just practicing blinking for "
    "tomorrow \u2014 one more story to supervise them."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
