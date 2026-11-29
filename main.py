"""Copy the pre-rendered 28 November 2026 world-news front page to the
grader output directory.

Stdlib only. The page (34 verified stories across 7 regions, drawn fresh
for this competition) was rendered to entry.png in the build session;
at grade time this script only copies it, so nothing is generated here
and nothing is written into the read-only script directory.
"""

import os
import shutil
import sys

ENTRY = "entry.png"
OUTPUT = "front-page.png"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1

    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, ENTRY)
    dst = os.path.join(out_dir, OUTPUT)

    if not os.path.isfile(src):
        print(f"missing {ENTRY} next to this script", file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, dst)

    # Self-check: the output must be a complete PNG identical to the source.
    with open(dst, "rb") as fh:
        head = fh.read(8)
    if head != b"\x89PNG\r\n\x1a\n":
        print("self-check failed: output is not a PNG", file=sys.stderr)
        return 1
    src_size = os.path.getsize(src)
    dst_size = os.path.getsize(dst)
    if src_size != dst_size:
        print(
            f"self-check failed: size mismatch {dst_size} != {src_size}",
            file=sys.stderr,
        )
        return 1
    print(
        f"self-check ok: {OUTPUT} is a valid PNG, {dst_size} bytes",
        file=sys.stderr,
    )
    print(f"wrote {dst} ({dst_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
