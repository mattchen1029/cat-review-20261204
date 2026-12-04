"""Cat Review: one-star review, written by the cat.

Reads the entry text from entry.txt (kept next to this file) and writes
it to <output-dir>/entry.txt, where the output dir is argv[1] when given,
/output when it exists, and ./output otherwise. The entry is a single
one-star review in the voice of a house cat, of its owner's
work-from-home setup: roughly 20 words, inside the 1-130 character gate.
"""

import os
import sys


def load_entry():
    """Read the exact entry text from entry.txt beside this file."""
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), encoding="utf-8") as f:
        return f.read()


def validate_entry(text):
    """Check the entry before writing: it must be non-blank, carry the
    one-star verdict, stay inside the 1-130 character gate, and sit near
    the roughly-20-words target (the gate is hard; the word count is a
    guide, so allow a little slack either way)."""
    assert text.strip(), "entry is blank"
    assert text.startswith("One star"), "entry does not open as a one-star review"
    assert 1 <= len(text) <= 130, f"entry length {len(text)} outside 1-130"
    words = len(text.split())
    assert 15 <= words <= 30, f"entry word count {words} far from ~20"
    return True


def resolve_output_dir(argv):
    """Output dir: argv[1] if given, else /output when it exists, else ./output."""
    if len(argv) > 1:
        return argv[1]
    if os.path.isdir("/output"):
        return "/output"
    return "output"


def main(argv):
    print("[cat-review] loading entry text")
    text = load_entry()
    print(f"[cat-review] entry is {len(text)} chars, {len(text.split())} words")
    print("[cat-review] validating entry text")
    validate_entry(text)
    out_dir = resolve_output_dir(argv)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"[cat-review] wrote {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
