"""Review of the most boring object in one line — make.fun entry.

The plug review is kept as labelled sections, stitched together in a
fixed order, checked rule by rule against the bounty gate, and written
to the grader's output directory only. Nothing is ever written into
the repository itself.
"""

import os
import sys

SECTIONS = {
    "subject": "The beige wall plug: ",
    "record": "47 years of service, zero complaints, ",
    "twist": "and ticket #4821 is the most exciting thing "
             "that ever happened to it.",
}

ORDER = ("subject", "record", "twist")

LOWER = 1
UPPER = 200
FORBIDDEN = ("\u200b", "\ufeff", "\u00ad")


def section_text(name):
    """Return the text of one labelled section."""
    return SECTIONS[name]


def assemble_review():
    """Join the labelled sections in order into the one-line review."""
    return "".join(section_text(name) for name in ORDER)


def _check_length(line, problems):
    """Collect a problem when the line is outside the 1-200 gate."""
    if not (LOWER <= len(line) <= UPPER):
        problems.append(f"length {len(line)} outside gate {LOWER}-{UPPER}")


def _check_single_line(line, problems):
    """Collect problems when the line is not one clean line."""
    if "\n" in line or "\r" in line:
        problems.append("line contains a newline")
    if line != line.strip():
        problems.append("line has leading or trailing whitespace")


def _check_visible(line, problems):
    """Collect problems when the line hides control or invisible chars."""
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        problems.append("line contains a control character")
    if any(ch in line for ch in FORBIDDEN):
        problems.append("line contains an invisible character")


def check(line):
    """Run every gate rule and report all problems at once."""
    problems = []
    _check_length(line, problems)
    _check_single_line(line, problems)
    _check_visible(line, problems)
    if problems:
        raise ValueError("gate failed: " + "; ".join(problems))
    return line


def deliver(line):
    """Write the line to the grader's output directory only."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(line.encode("utf-8"))
    with open(path, "rb") as f:
        written = f.read()
    if written != line.encode("utf-8"):
        raise ValueError("read-back mismatch: entry.txt differs from the line")
    return path


def run():
    line = check(assemble_review())
    deliver(line)
    return 0


if __name__ == "__main__":
    sys.exit(run())
