"""Your Houseplant's One-Line Review of You.

Writes the plant's one-line review to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os

LINE = (
    "Three stars. Waters me like I am a rumor, moves me for the Wi-Fi "
    "router\u2019s feelings, but the sunlight is great and I have only "
    "died twice."
)


def main() -> None:
    # Self-check the competition gate: one line, 1-199 chars, in the plant's voice.
    assert 1 <= len(LINE) <= 199, f"entry is {len(LINE)} chars, gate is 1-199"
    assert "star" in LINE.lower(), "a review should carry its rating"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
