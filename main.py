"""Just One More Dependency - entry program.

Writes one funny single-line excuse an AI agent could give for needing
just one more dependency (1-200 characters, one read) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output) and prints it. The line
was picked from a 30-candidate pool across eight premise clusters;
five finalists are committed as successive revisions, champion last.
Each revision changes only the LINE below (and its revision note).
"""

import os

# Revision 3: fresh news next week.
LINE = "The audit found 14 vulnerabilities; this fixes one and adds nine, so next week we'll have fresh news."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
