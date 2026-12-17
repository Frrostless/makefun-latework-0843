"""The Funniest Excuse for Being Late to Work - entry program.

Writes one funny excuse for being late to work, ridiculous yet
believable and sayable to a manager, to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output) and prints it. The line was picked from a
32-candidate pool across eight premise clusters, prescreened with a
local selector; five finalists are committed as successive revisions,
champion last. This revision: 5, champion, we need to talk.
"""

import os

LINE = "My wife texted 'we need to talk' at 8:58, so I sat in the car park rehearsing apologies until 'about curtains' at 9:24."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
