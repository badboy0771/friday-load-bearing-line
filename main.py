"""One Line, Real Pain: Deploying on a Friday.

A single funny line about deploying code on a Friday, written to
/output/entry.txt for the make.fun judge. The joke is the smallest
possible deploy with the largest possible blast radius: a one-line
fix shipped minutes before the weekend, and the six-minute gap
between confidence and discovery. No stock "see you Monday" or
"weekend on call" phrasing -- the pain here is specific: the line
looked decorative, checkout disagreed.
"""

import os

# The entry: one line, well under the 140-character gate.
# Setup (Friday 4:58pm, a one-line fix nobody feared), turn
# (5:04pm, the line was load-bearing), punchline (checkout was
# the building it held up). Recognisable to anyone who has ever
# called a diff "tiny" out loud before a weekend.
ENTRY = (
    "Deployed a one-line fix Friday at 4:58pm. By 5:04, I learned "
    "that line was load-bearing \u2014 and checkout was the building."
)

# Gate sanity: 1..140 characters, not only white space.
assert 1 <= len(ENTRY) <= 140 and ENTRY.strip()
assert "\n" not in ENTRY


def main() -> None:
    # The grader runs this program in a sandbox (cwd /) and reads
    # /output/entry.txt as a different user, so write the file
    # directly (no tempfile.mkstemp, whose 0600 mode the grader
    # cannot read) and chmod it world-readable before exiting.
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
