"""One line: the funniest excuse for skipping a meeting.

Writes the entry to /output/entry.txt.
No dependencies, no network, deterministic.
"""

from pathlib import Path

EXCUSE = "Sorry, can't join \u2014 my dog ate my meeting invite, and honestly, he's the only one of us who read it."


def main():
    text = EXCUSE.strip()
    assert 1 <= len(text) <= 140, "entry must be 1-140 characters"
    assert "\n" not in text, "entry must be a single line"
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
