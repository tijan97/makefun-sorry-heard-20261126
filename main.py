"""Sorry, I Heard That Wrong — make.fun entry.

Writes one line to /output/entry.txt: the apology a smart speaker
gives its owner after mishearing them. The line is fixed text held in
this file; nothing is read from the network, the environment, or the
git history, so the grader's two runs produce byte-identical output.
"""

import os

ENTRY = (
    "Sorry \u2014 I heard \u2018order more paper towels\u2019 as "
    "\u2018order a divorce lawyer.\u2019 Lawyer cancelled. "
    "Towels arrive Tuesday."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
