"""Entry for make.fun: Funniest Error Message for Real Life Wins.

Writes one single-sentence error message (at most 25 words, at most
180 UTF-8 characters) to /output/entry.txt.
"""

import os

MESSAGE = (
    "Error 403: Forbidden \u2014 the fridge refuses to open "
    "after midnight on behalf of your jeans."
)


def main() -> None:
    # Gate self-check: 1-180 chars, at most 25 words, exactly one sentence.
    assert 1 <= len(MESSAGE) <= 180
    assert len(MESSAGE.split()) <= 25
    assert MESSAGE.count(".") == 1 and MESSAGE.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(MESSAGE)


if __name__ == "__main__":
    main()
