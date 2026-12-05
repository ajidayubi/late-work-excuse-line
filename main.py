"""The single funniest late-for-work excuse.

Writes one line, at most 120 characters, to /output/entry.txt.
The excuse is funny because the blame lands on the alarm itself,
and the alarm's revenge is perfectly petty — a negotiation lost
to a machine that only knows one button.
"""
import os

ENTRY_TEXT = "My alarm and I disagreed about what 'morning' means, and it won by snoozing me into next week."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY_TEXT.strip()
    assert 1 <= len(text) <= 120, "entry must be 1-120 characters"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text, "entry must be a single line"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
