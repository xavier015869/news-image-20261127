# news-image-20261127: "The World" front page for Friday 27 November 2026.
#
# The entry is a program that writes one image to /output/entry.png.
# The image itself is drawn and shipped in this repository as entry.png,
# so the program's job is to place that exact file at the output path,
# byte for byte, and to refuse to write anything else. It reads nothing
# from the network and nothing outside this repository.
#
# Run it outside the grader with:
#   mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

import hashlib
import os
import shutil
import sys

# PNG files start with these eight bytes; check them so a damaged
# or truncated image is never submitted as if it were fine.
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"

# The kit caps the entry at 1 MiB; the shipped image is far below that,
# but check anyway so a future edit cannot silently break the gate.
MAX_BYTES = 1_048_576


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    target = os.path.join(out_dir, "entry.png")

    with open(source, "rb") as handle:
        magic = handle.read(len(PNG_MAGIC))
    if magic != PNG_MAGIC:
        print("entry.png is not a PNG file", file=sys.stderr)
        return 1

    size = os.path.getsize(source)
    if size > MAX_BYTES:
        print(f"entry.png is {size} bytes, over the 1 MiB cap", file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(source, target)

    # The grader runs this program twice and both runs must write the
    # same bytes, so confirm the copy is byte-identical to the source
    # instead of trusting the copy call.
    digest = lambda path: hashlib.sha256(open(path, "rb").read()).hexdigest()
    if digest(source) != digest(target):
        print("copied entry.png does not match the shipped image", file=sys.stderr)
        return 1

    print(f"wrote {target} ({size} bytes, sha256 {digest(target)[:12]}...)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
