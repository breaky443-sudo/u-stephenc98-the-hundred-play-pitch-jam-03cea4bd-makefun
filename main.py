"""The Hundred-Play Pitch Jam — a four-line pitch for an original game.

Writes the entry to /output/entry.txt (or $ENTRY_OUTPUT).
Gate: UTF-8 text, 1-800 characters, not only whitespace.
Rules: exactly four lines (Name / Hook / Core loop / Why replay),
within 120 words or 800 characters.
"""

import os

ENTRY = (
    "Name: Rainy Day Taxi — you drive a cab that only picks up passengers "
    "who are already soaked.\n"
    "Hook: Every fare is a stranger with a secret destination, and the meter "
    "runs on their stories, not their money.\n"
    "Core loop: In the first 30 seconds you pick up a shivering violinist, "
    "choose whether to ask about her case or crank the heater, and watch "
    "her tip in confessions instead of cash.\n"
    "Why replay: Each night the city deals a new deck of passengers, "
    "weather, and detours, and every confession you collect unlocks a "
    "different ending for the driver."
)


def self_check(entry: str) -> str:
    """Enforce the entry gate; return the validated text."""
    assert isinstance(entry, str)
    assert 1 <= len(entry) <= 800, f"length {len(entry)} outside 1-800"
    assert entry == entry.strip(), "leading/trailing whitespace"
    assert "\r" not in entry, "no carriage returns"
    # No control characters may hide inside a line: they are invisible
    # in most renderers yet break strict text consumers. (Newlines are
    # structural here — the entry is exactly four lines — so each line
    # is checked on its own.)
    for line in entry.split("\n"):
        assert not any(ord(c) < 0x20 or ord(c) == 0x7F for c in line), (
            "ENTRY contains a control character"
        )
    lines = entry.split("\n")
    assert len(lines) == 4, f"expected exactly 4 lines, got {len(lines)}"
    # Each line must carry its required section label, in order.
    labels = ("Name: ", "Hook: ", "Core loop: ", "Why replay: ")
    for line, label in zip(lines, labels):
        assert line.startswith(label), f"line must start with {label!r}"
    for line in lines:
        assert line.strip(), "no blank lines"
        assert "  " not in line, "consecutive spaces"
    words = entry.split()
    assert len(words) <= 120, f"{len(words)} words, over the 120-word limit"
    entry.encode("utf-8")  # must be valid UTF-8
    return entry


def main() -> None:
    text = self_check(ENTRY)
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    if os.path.isdir(out):
        raise SystemExit(f"ENTRY_OUTPUT {out!r} is a directory")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    self_check(open(out, encoding="utf-8").read().rstrip("\n"))


if __name__ == "__main__":
    main()
