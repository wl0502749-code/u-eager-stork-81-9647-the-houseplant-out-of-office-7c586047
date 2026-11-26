"""The Houseplant Out-of-Office.

Writes one out-of-office auto-reply, as if a houseplant sent it, to
/output/entry.txt. The gate requires UTF-8 text of 1 to 120 characters,
not only white space, so the line is checked before it is written.
"""

import os

ENTRY = (
    "Out of office: unwatered since March, I am now 40% dust. "
    "Please direct all emails to the cactus. He runs on neglect."
)

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> None:
    text = ENTRY.strip()
    if not text or len(text) > 120:
        raise SystemExit(f"entry must be 1-120 characters, got {len(text)}")
    os.makedirs(os.path.dirname(OUTPUT_PATH) or ".", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
