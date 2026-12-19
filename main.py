"""Write the pillow's midnight text to /output/entry.txt.

The joke is built like evidence in a tiny trial: the sleeper's three
offences, the cat's alibi, and finally the one exhibit only a pillow
could produce -- a wet spot in the shape of the sleeper's mouth.
"""

import os

ENTRY = (
    "You drooled, snored, then blamed the cat. "
    "The cat has an alibi; I have a wet spot shaped exactly like your mouth."
)


def main() -> None:
    # Gate: UTF-8 text, 1 to 140 characters, not only white space,
    # and the brief asks for the line to finish with a period.
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert ENTRY.strip()
    assert ENTRY.endswith(".")
    # 113 characters: comfortably inside the 140-character gate, so the
    # punchline lands without any padding.

    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
