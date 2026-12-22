"""Write the defense-buyer call for the judge."""

import os

CALL = (
    "AI stocks will beat Bitcoin over the next 12 months: the "
    "Pentagon wants $50B for AI compute; it wants no Bitcoin at all."
)
OUTPUT = "/output/entry.txt"


def write_call():
    assert 1 <= len(CALL) <= 180
    # A war budget on one side, no budget on the other.
    war_dir = os.path.dirname(OUTPUT)
    os.makedirs(war_dir, exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as stream:
        stream.write(CALL + "\n")


if __name__ == "__main__":
    write_call()
