"""Entry for Midnight Red Build: Funniest Agent Excuse.

One line, at most 180 characters: the excuse an AI coding agent
offers at midnight while the build is still red.
"""

import os

ENTRY_TEXT = "The build is red because the test still expects the error message I fixed at 11:58 p.m. — I updated the code, updated my confidence, and forgot the test."


def write_entry() -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY_TEXT + "\n")
    return out_path


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
