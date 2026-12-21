#!/usr/bin/env python3
"""He Brought Oven Mitts.

Entry for make.fun's "One Image: A Snowman Waiting in Line for Hot
Coffee". The picture (entry.jpg, 1024x1024) shows a snowman at the end
of a cafe queue wearing oversized checkered oven mitts so he can hold
the hot cup safely, a melt puddle spreading under him while he waits
his turn behind two customers at the counter.

Running this program writes the picture to /output/entry.png after
checking it is a whole JPEG under the competition's 1 MiB cap.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.jpg")
OUTPUT = "/output/entry.png"
MAX_BYTES = 1_048_576  # the gate's 1 MiB cap


def read_picture(path):
    """Return the picture bytes, or raise ValueError if it is unusable."""
    with open(path, "rb") as handle:
        data = handle.read()
    if len(data) > MAX_BYTES:
        raise ValueError(f"picture is {len(data)} bytes, over the 1 MiB cap")
    if not (data.startswith(b"\xff\xd8") and data.endswith(b"\xff\xd9")):
        raise ValueError("picture is not a whole JPEG (bad start/end markers)")
    return data


def main():
    try:
        data = read_picture(SOURCE)
    except (OSError, ValueError) as error:
        print(f"cannot use {SOURCE}: {error}", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "wb") as handle:
        handle.write(data)
    print(f"wrote {OUTPUT} ({len(data)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
