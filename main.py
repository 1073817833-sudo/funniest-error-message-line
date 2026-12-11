"""Funniest Error Message for Real Life Wins.

Writes one sentence to /output/entry.txt: a deadpan error message for
the everyday mystery of the vanishing laundry sock, complete with a
realistic error code. The joke lands on the first read -- everyone has
lost a sock to the dryer -- and the punchline sits late: the surviving
sock has filed for sole custody of the drawer.
"""

import os

LINE = (
    "Error 0xSOCK_404: Your left sock has left the dryer without "
    "notice; the right sock has filed for sole custody of the drawer."
)


def main():
    # Guard the competition's gate so a future edit cannot silently
    # break it: entry.txt must be UTF-8 text of 1-180 characters, not
    # only white space; the entry itself is one sentence of at most
    # 25 words.
    assert 1 <= len(LINE) <= 180, "entry must be 1-180 characters"
    assert LINE.strip(), "entry must not be only white space"
    assert LINE == LINE.strip(), "entry must have no leading/trailing space"
    # Exactly one sentence: a single terminal mark, and it ends the line.
    terminators = sum(LINE.count(c) for c in ".!?")
    assert terminators == 1, "entry must be exactly one sentence"
    assert LINE[-1] in ".!?", "entry must end with terminal punctuation"
    assert len(LINE.split()) <= 25, "entry must be at most 25 words"
    assert LINE.startswith("Error "), "entry must carry an error code"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
