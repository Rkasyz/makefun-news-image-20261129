#!/usr/bin/env python3
"""news-image-20261129: write the day's front page to /output/entry.png.

The entry is a newspaper front page, "THE WORLD IN ONE DAY", summing up
Sunday 29 November 2026: Spain's snap general election, the magnitude 5.0
quake off California, the Honduras bus crash, Palmeiras winning the Copa
Libertadores, India v New Zealand day three in Christchurch, and PSG's
ninth straight Ligue 1 win. The picture is drawn at build time and shipped
beside this program as entry.png; this program only copies it, after
checking that it is a whole, in-limits PNG, and writes it atomically so a
run either produces the exact file or nothing at all.

Standard library only. No network, no randomness, no clock: two runs write
the same bytes.
"""

import hashlib
import os
import struct
import sys
import zlib

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576
MAX_WIDTH = 1024
MAX_HEIGHT = 1024
SOURCE_NAME = "entry.png"


def picture_problems(data):
    """Each gate limit the PNG bytes in `data` break, as plain strings."""
    found = []
    if len(data) > MAX_BYTES:
        found.append(
            "picture cap: %s is %d bytes (max %d)"
            % (SOURCE_NAME, len(data), MAX_BYTES)
        )
    if len(data) < 8 or data[:8] != PNG_MAGIC:
        found.append("picture: %s is not a PNG (bad magic)" % SOURCE_NAME)
        return found
    size = png_size(data)
    if size is None:
        found.append("picture: %s has no readable IHDR" % SOURCE_NAME)
        return found
    width, height = size
    if width > MAX_WIDTH or height > MAX_HEIGHT:
        found.append(
            "picture cap: %s is %dx%d pixels (max %dx%d)"
            % (SOURCE_NAME, width, height, MAX_WIDTH, MAX_HEIGHT)
        )
    if width < 1 or height < 1:
        found.append(
            "picture cap: %s is %dx%d pixels (min 1x1)"
            % (SOURCE_NAME, width, height)
        )
    return found


def png_size(data):
    """(width, height) from the IHDR chunk, or None when it is not there."""
    if len(data) < 24 or data[12:16] != b"IHDR":
        return None
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def png_whole(data):
    """True when every PNG chunk parses, each CRC matches, and IEND ends it.

    Walks the chunk stream from the magic: length, type, payload, CRC. A
    truncated file, a bad CRC, or a missing IEND all fail the walk.
    """
    if len(data) < 8 or data[:8] != PNG_MAGIC:
        return False
    pos = 8
    seen_iend = False
    while pos + 8 <= len(data):
        length = struct.unpack(">I", data[pos:pos + 4])[0]
        ctype = data[pos + 4:pos + 8]
        end = pos + 8 + length + 4
        if end > len(data):
            return False
        stored_crc = struct.unpack(">I", data[end - 4:end])[0]
        actual_crc = zlib.crc32(ctype + data[pos + 8:end - 4]) & 0xFFFFFFFF
        if stored_crc != actual_crc:
            return False
        if ctype == b"IEND":
            seen_iend = True
            return end == len(data) and seen_iend
        pos = end
    return False


def sha256_hex(data):
    return hashlib.sha256(data).hexdigest()


def copy_picture(source_path, output_dir):
    """Validate entry.png, then write it to <output_dir>/entry.png.

    The write is atomic (temporary file in the same directory, then a
    rename), and the bytes written are hashed again and compared with the
    source, so a partial or altered copy is caught before we report success.
    Returns (bytes_written, width, height, sha256).
    """
    with open(source_path, "rb") as handle:
        data = handle.read()
    problems = picture_problems(data)
    if not png_whole(data):
        problems.append("picture: %s is not a whole PNG" % SOURCE_NAME)
    if problems:
        for line in problems:
            print("main.py: " + line, file=sys.stderr)
        raise SystemExit(1)
    width, height = png_size(data)
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, SOURCE_NAME)
    staging = target + ".tmp"
    with open(staging, "wb") as handle:
        handle.write(data)
        handle.flush()
        os.fsync(handle.fileno())
    os.replace(staging, target)
    with open(target, "rb") as handle:
        written = handle.read()
    if sha256_hex(written) != sha256_hex(data):
        print("main.py: output hash does not match source", file=sys.stderr)
        raise SystemExit(1)
    return len(written), width, height, sha256_hex(written)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source_path = os.path.join(here, SOURCE_NAME)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    size, width, height, digest = copy_picture(source_path, output_dir)
    print(
        "entry.png: %d bytes, %dx%d, sha256 %s -> %s"
        % (size, width, height, digest, os.path.join(output_dir, SOURCE_NAME))
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
