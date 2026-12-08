# SPDX-License-Identifier: MIT
"""One Warning Label That Should Exist.

Writes a single warning label, exactly as it would be printed,
to entry.txt in the output directory.
"""

import os

LINE = "Warning: contents may be scalding on the outside and still frozen at the center."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
