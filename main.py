"""Just One More Dependency - entry program.

Writes one funny single-line excuse an AI agent could give for needing
just one more dependency (1-200 characters, one read) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output) and prints it. The line
was picked from a 30-candidate pool across eight premise clusters;
five finalists are committed as successive revisions, champion last.
Each revision changes only the LINE below (and its revision note).
"""

import os

# Revision 5: champion, ninety-two percent reduction.
LINE = "It deletes 3,000 lines of my code and adds 40,000 of someone else's, which is a 92% reduction if you only count mine."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
