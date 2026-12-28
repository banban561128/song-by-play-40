"""The song on repeat in your headphones the longest.

Creative logic: the line names a real, specific song ("Someone Like You")
and makes the replay count do the narrative work. 187 plays after being
blocked is grief as a number; by play 40 the reason for pressing replay
has quietly changed — it is no longer about her, it is about checking
whether Adele has learned her name. That final turn is the whole entry:
the loop outlasts the heartbreak and becomes a habit with its own joke,
which is exactly why a song stays on repeat longest.
"""

import os

ENTRY = (
    'I played "Someone Like You" 187 times after she blocked me, '
    "and by play 40 I was just checking if Adele had learned her name."
)


def validate(entry):
    """Check the entry satisfies the contest constraints."""
    assert 1 <= len(entry) <= 200, f"entry length {len(entry)} out of range"
    assert entry.count(".") == 1, "entry must be a single sentence"
    assert "\n" not in entry, "entry must be one line"
    assert '"Someone Like You"' in entry
    assert "187 times" in entry
    assert "blocked me" in entry
    assert "by play 40" in entry
    assert entry.endswith("learned her name.")
    # Adele is named only at the end so the reversal lands last: the
    # singer, not the ex, is who the narrator is listening for by then.
    assert "Adele" in entry.split("by play 40", 1)[1]


def main():
    validate(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except PermissionError:
        os.makedirs("./output", exist_ok=True)
        out_path = "./output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    with open(out_path, encoding="utf-8") as f:
        assert f.read() == ENTRY, "read-back mismatch"
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
