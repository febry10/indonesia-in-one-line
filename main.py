"""Indonesia in One Line — make.fun entry.

Writes a single 122-character line promoting Indonesia to the world
to /output/entry.txt, per the bounty gate (UTF-8 text, 1-280 chars).

The line: one concrete dawn scene in Yogyakarta — the smell of clove
cigarettes and frying tempeh, Borobudur rising out of the mist — and a
plain invitation to come stand in it. One vivid detail, deadpan tone,
no slogan, no punchline.
"""

import os

LINE = (
    "In Yogyakarta, dawn smells of clove cigarettes and frying tempeh "
    "while Borobudur rises out of the mist \u2014 come stand in it."
)

OUTPUT_PATH = "/output/entry.txt"


def verify_written() -> None:
    """Read the output back and assert it is byte-exact and gate-valid.

    The bounty gate requires /output/entry.txt to be UTF-8 text of
    1 to 280 characters, not only whitespace. Anything else scores 0
    and never reaches the judge, so fail loudly here instead.
    """
    with open(OUTPUT_PATH, "rb") as f:
        raw = f.read()
    text = raw.decode("utf-8")
    assert raw == LINE.encode("utf-8"), "output bytes differ from LINE"
    assert 1 <= len(text) <= 280, f"length {len(text)} outside 1-280"
    assert text.strip(), "output is only whitespace"
    print(f"Verified: {len(text)} chars, {len(raw)} bytes, byte-exact")


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"Wrote {len(LINE)} characters to {OUTPUT_PATH}")
    verify_written()


if __name__ == "__main__":
    main()
