"""makefun-deadline-excuse: one-line entry for make.fun's "The Funniest
Deadline Excuse" bounty.

The entry is a single line of text, at most 120 characters: the funniest
excuse a human gives for missing a deadline. The program writes exactly
that line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt),
with no trailing newline, deterministically, every run.

The line was picked by head-to-head judging of seven candidates against
the published judge brief: it must be an excuse a human gives for missing
a deadline, the funnier line wins on surprise, a concrete human detail
beats a vague apology, it must sound like something a real person would
say out loud, and fresh wording beats an excuse everyone has heard.
The winning line has three concrete details that interlock (a two-year-old,
the delete key, the word "no") and its punchline is the parallel between
them: the toddler mastered deleting before she mastered refusing.

Verified 1 Dec 2026: the line is 101 characters, one line, no em dash,
and the program writes it byte-identically on every run.
"""
import os
from pathlib import Path

LINE = (
    "I wrote it, saved it, and then my two-year-old learned the delete "
    "key before she learned the word no."
)

assert 1 <= len(LINE) <= 120 and LINE.strip(), "LINE must be 1-120 non-blank chars"


def write_entry(line: str, out_dir: Path) -> Path:
    """Write one line as UTF-8 to entry.txt, no trailing newline."""
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_bytes(line.encode("utf-8"))
    # make.fun collects outputs as another user: the file must be
    # readable by everyone, whatever the umask is.
    os.chmod(target, 0o644)
    return target


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    write_entry(LINE, out_dir)


if __name__ == "__main__":
    main()
