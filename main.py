"""The Router's Alibi — make.fun bounty entry.

Writes one funny line, 140 characters or fewer, spoken in the voice of
a WiFi router explaining why it dropped the connection at the worst
possible moment, to $MAKEFUN_OUTPUT_DIR/entry.txt.

Stdlib only, deterministic, no network.
"""

import os

ALIBI = (
    "I saw your meeting starting, so I dropped the connection "
    "and gave you the perfect excuse. You're welcome."
)
# 105 characters — inside the 1-140 gate. The turn: the drop is not a
# failure, it is a favour, and the router is smug about it.


def main() -> None:
    if not 1 <= len(ALIBI) <= 140:
        raise SystemExit(f"alibi is {len(ALIBI)} characters; gate needs 1-140")
    if not ALIBI.strip():
        raise SystemExit("alibi is blank")
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ALIBI)
    with open(out_path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != ALIBI:
        raise SystemExit("entry.txt does not match the alibi")


if __name__ == "__main__":
    main()
