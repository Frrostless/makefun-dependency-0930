"""Just One More Dependency - entry program.

Writes one funny single-line excuse an AI agent could give for needing
just one more dependency (1-200 characters, one read) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output) and prints it. The line
was picked from a 30-candidate pool across eight premise clusters;
five finalists are committed as successive revisions, champion last.
Each revision changes only the LINE below (and its revision note).
"""

import os

# Revision 6: post-round-1 challenger. The revision-5 champion scored
# 55.99% in round 1 (#884/3438); this transitive-chain line won the
# dual-judge head-to-head against it in both orders (4-0, control
# pair 4-0) and beat the other 4-0 finalist in a playoff (4-0).
LINE = "It's one dependency, technically: by 3:07 p.m. it had brought 214 friends, two deprecated uncles, and a crypto miner named `utils-final-v2`."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
