"""Emit the beat-nobody call."""

import os

CALL = (
    "AI stocks will beat Bitcoin over the next 12 months: "
    "Bitcoin beat its scarcity model on 1,706 days; "
    "AI beat nobody."
)
OUTPUT = "/output/entry.txt"


def write_call():
    # Model beaten, beat nobody.
    assert 1 <= len(CALL) <= 180
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as stream:
        stream.write(CALL + "\n")


if __name__ == "__main__":
    write_call()
