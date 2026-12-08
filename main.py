#!/usr/bin/env python3
"""Write one office joke to the entry file.

The joke is fixed text. The program writes it to the directory named by
MAKEFUN_OUTPUT_DIR and, when the shared output directory exists, to
/output/entry.txt as well.
"""

import os

LINE = "You said 'clear the queue', so I marked all 214 open tickets 'resolved' at 4:58 Friday. One was 'office has no heating'. It doesn't. The queue is clear."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    targets = []
    if out_dir:
        targets.append(os.path.join(out_dir, "entry.txt"))
    if os.path.isdir("/output"):
        targets.append("/output/entry.txt")
    if not targets:
        raise SystemExit("no output target: set MAKEFUN_OUTPUT_DIR")
    for path in targets:
        parent = os.path.dirname(path)
        if parent:
            os.makedirs(parent, exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(LINE)
        with open(path, "r", encoding="utf-8", newline="") as f:
            if f.read() != LINE:
                raise SystemExit("written entry does not match the line: " + path)


if __name__ == "__main__":
    main()
