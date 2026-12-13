#!/usr/bin/env python3
"""Emit the one judged image: a cat who is clearly innocent.

The picture tells the whole story without a caption. An orange tabby
sits bolt upright on a wooden floor, paws together, chin lifted,
gazing off to the side as if the spilled sack of flour behind him
belongs to some other household entirely. Between the sack and the
cat runs a neat trail of white paw prints, each one pointing the
same way, and the flour dusted across his nose and front paws
finishes the evidence he is pretending not to notice.

Why the runner is shaped this way:

* The artwork ships inside the repository as ``cat.png`` (1600x1600),
  chosen and approved by the team before packaging. This script does
  not redraw, crop, filter, or recompose it; the gag depends on the
  exact spacing between sack, paw prints, and cat, so the bytes are
  delivered untouched.
* The source image is located from this file's own directory, because
  a judging harness may start the script from an unrelated working
  directory and a relative lookup would then fail or read a stranger.
* Before copying, the PNG signature is checked. Shipping a truncated
  or mislabelled file would waste the entry, so a bad header stops
  the run with a clear error instead of emitting a broken artifact.
* The destination is ``$MAKEFUN_OUTPUT_DIR/entry.png``, falling back
  to ``/output/entry.png`` when the variable is unset. The folder is
  created when missing, and the file mode is set to 0644 so whatever
  reads the artifact next is not blocked by permissions.
* Nothing here touches the network, the clock, or randomness, and no
  third-party library is needed: the standard library copies bytes,
  so two runs always produce byte-identical output.
* The posture is the punchline, so nothing in this file tries to be
  cleverer than the cat: no caption is burned in, no arrow points at
  the paw prints, and no border frames the scene. A judge who sees
  the thumbnail for two seconds should already be smiling at a cat
  performing innocence with flour on his face.
"""

import os
import sys
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def complain(text):
    print(f"error: {text}", file=sys.stderr)
    return 1


def run():
    folder = Path(__file__).resolve().parent
    source = folder / "cat.png"
    try:
        data = source.read_bytes()
    except OSError as problem:
        return complain(f"cannot read {source}: {problem}")

    if not data.startswith(PNG_SIGNATURE):
        return complain("cat.png does not start with a PNG signature")
    if len(data) < 100_000:
        return complain("cat.png is suspiciously small for a 1600x1600 image")

    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        target_dir.mkdir(parents=True, exist_ok=True)
        target = target_dir / "entry.png"
        target.write_bytes(data)
        os.chmod(target, 0o644)
    except OSError as problem:
        return complain(f"cannot write output: {problem}")

    print(f"wrote {target} ({len(data)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(run())
