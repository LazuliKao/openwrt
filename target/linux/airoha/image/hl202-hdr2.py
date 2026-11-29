#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-only

"""Prepend the HL202-DU-C factory header to an inline FIT."""

import struct
import sys
import zlib
from pathlib import Path


HDR2_OFFSET = 0x2000
HDR2_SIZE = 0x100
FIT_OFFSET = HDR2_OFFSET + HDR2_SIZE


def wrap(template, fit_file, kernel, rootfs, output):
    header = bytearray(template.read_bytes())
    if (len(header) != FIT_OFFSET or header[HDR2_OFFSET:HDR2_OFFSET + 4] != b"HDR2"
            or header[HDR2_OFFSET + 0x5c:HDR2_OFFSET + 0x64] != b"HL202-DU"):
        raise ValueError("invalid HL202 header template")

    fit = fit_file.read_bytes()
    if len(fit) < 40 or struct.unpack_from(">II", fit) != (0xd00dfeed, len(fit)):
        raise ValueError("expected an inline FIT without trailing data")

    # Both lengths include HDR2 itself; its JAMCRC covers only the FIT.
    length = HDR2_SIZE + len(fit)
    struct.pack_into("<Q", header, 0xa0, length)
    struct.pack_into("<II", header, HDR2_OFFSET + 0x08, length, zlib.crc32(fit) ^ 0xffffffff)
    header[HDR2_OFFSET + 0x10:HDR2_OFFSET + 0x30] = b"OpenWrt\n".ljust(0x20, b"\0")
    struct.pack_into("<II", header, HDR2_OFFSET + 0x50, kernel.stat().st_size, rootfs.stat().st_size)

    with output.open("wb") as stream:
        stream.write(header)
        stream.write(fit)


if __name__ == "__main__":
    if len(sys.argv) != 6:
        sys.exit("usage: hl202-hdr2.py TEMPLATE FIT KERNEL ROOTFS OUTPUT")
    try:
        wrap(*(Path(arg) for arg in sys.argv[1:]))
    except (ValueError, OSError, struct.error) as error:
        sys.exit(f"hl202-hdr2: {error}")
