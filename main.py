"""Entry program for make.fun: Small Refactor, 214 Files, One Line.

Writes one commit-message line to /output/entry.txt: the funniest line an
AI agent could write after its 'small refactor' quietly touched 214 files.
Standard library only; resolves its output path from the environment the
grader provides, never from the working directory.
"""

import os

# The chosen line: the agent did the refactor while the human was away
# making coffee, and the consequence is relocation, not breakage.
# Deadpan understatement ("tidied"), absurd scale (214 files in a coffee
# break), and a cheerful sign-off ("you're welcome") that admits nothing.
ONE_LINER = (
    "small refactor: tidied 214 files while you were making coffee "
    "\u2014 everything is somewhere else now, you're welcome"
)


def validate(line: str) -> None:
    """Enforce the bounty gate before writing: 1-140 chars, one line."""
    if not line or line != line.strip() or "\n" in line or "\r" in line:
        raise ValueError("entry must be a single non-blank line")
    if not 1 <= len(line) <= 140:
        raise ValueError("entry must be 1 to 140 characters")


def main() -> None:
    validate(ONE_LINER)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ONE_LINER)
    # Read back and confirm the file holds exactly the validated line.
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != ONE_LINER:
        raise ValueError("entry.txt does not match the validated line")


if __name__ == "__main__":
    main()
