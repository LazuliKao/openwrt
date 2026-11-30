#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-only

"""Check the raw HL202 B-slot image against its build-time rootfs input."""

import hashlib
import struct
import sys
import zlib
from pathlib import Path


ERASE_SIZE = 0x20000
MAX_SIZE = 30 * 1024 * 1024
HDR2_OFFSET = 0x2000
FIT_OFFSET = 0x2100


def align(value):
    return (value + ERASE_SIZE - 1) & ~(ERASE_SIZE - 1)


def fit_nodes(fit):
    """Parse the FDT structure without accepting external FIT data."""
    if len(fit) < 40:
        raise ValueError("truncated FIT header")
    magic, total, struct_off, strings_off, reserve_off, version, last, _, strings_len, struct_len = \
        struct.unpack_from(">10I", fit)
    if (magic != 0xd00dfeed or total != len(fit) or version < 17 or last > 17 or
            struct_off % 4 or reserve_off % 8 or
            struct_off < 40 or strings_off < 40 or reserve_off < 40 or
            struct_off + struct_len > total or strings_off + strings_len > total or
            reserve_off + 16 > total or
            not (struct_off + struct_len <= strings_off or strings_off + strings_len <= struct_off)):
        raise ValueError("invalid FIT structure bounds")
    strings = fit[strings_off:strings_off + strings_len]
    pos, end = struct_off, struct_off + struct_len
    nodes, stack = {}, []
    finished = False
    while pos + 4 <= end:
        token = struct.unpack_from(">I", fit, pos)[0]
        pos += 4
        if token == 1:  # FDT_BEGIN_NODE
            stop = fit.find(b"\0", pos, end)
            if stop < 0:
                raise ValueError("unterminated FIT node")
            try:
                name = fit[pos:stop].decode("ascii")
            except UnicodeDecodeError as error:
                raise ValueError("invalid FIT node name") from error
            if (not stack and (nodes or name)) or (stack and (not name or "/" in name)):
                raise ValueError("invalid FIT node hierarchy")
            path = (stack[-1].rstrip("/") if stack else "") + "/" + name
            path = path.rstrip("/") or "/"
            if path in nodes:
                raise ValueError("duplicate FIT node")
            nodes[path] = {}
            stack.append(path)
            pos = (stop + 4) & ~3
        elif token == 2:  # FDT_END_NODE
            if not stack:
                raise ValueError("unbalanced FIT node")
            stack.pop()
        elif token == 3:  # FDT_PROP
            if not stack or pos + 8 > end:
                raise ValueError("invalid FIT property")
            size, name_off = struct.unpack_from(">II", fit, pos)
            pos += 8
            stop = strings.find(b"\0", name_off)
            if stop < 0 or pos + size > end:
                raise ValueError("invalid FIT property bounds")
            try:
                name = strings[name_off:stop].decode("ascii")
            except UnicodeDecodeError as error:
                raise ValueError("invalid FIT property name") from error
            if not name or name in nodes[stack[-1]]:
                raise ValueError("duplicate or empty FIT property")
            nodes[stack[-1]][name] = fit[pos:pos + size]
            pos = (pos + size + 3) & ~3
        elif token == 4:  # FDT_NOP
            continue
        elif token == 9:  # FDT_END
            if stack or not nodes or pos != end:
                raise ValueError("invalid FIT end")
            finished = True
            break
        else:
            raise ValueError("unknown FIT token")
        if pos > end:
            raise ValueError("truncated FIT structure")
    if not finished:
        raise ValueError("missing FIT end")
    return nodes


def check_fit(fit, rootfs):
    nodes = fit_nodes(fit)
    try:
        if nodes["/configurations"]["default"] != b"conf@1\0" or \
                nodes["/configurations/conf@1"]["kernel"] != b"kernel@1\0" or \
                nodes["/configurations/conf@1"]["fdt"] != b"fdt@1\0":
            raise ValueError("unexpected FIT configuration")
        if nodes["/images/filesystem@1"]["data"] != rootfs:
            raise ValueError("FIT filesystem differs from build input")
        for name, expected_type in (("kernel@1", b"kernel\0"), ("fdt@1", b"flat_dt\0")):
            path = "/images/" + name
            props = nodes[path]
            data = props["data"]
            if not data or props["type"] != expected_type:
                raise ValueError("invalid FIT component")
            hashes = {nodes[key].get("algo"): nodes[key].get("value")
                      for key in nodes if key.startswith(path + "/") and
                      "/" not in key[len(path) + 1:]}
            if (hashes.get(b"crc32\0") != struct.pack(">I", zlib.crc32(data)) or
                    hashes.get(b"sha1\0") != hashlib.sha1(data).digest()):
                raise ValueError("FIT component checksum mismatch")
    except KeyError as error:
        raise ValueError("required FIT node or property missing") from error


def check(image, rootfs):
    if not image or len(image) > MAX_SIZE or len(image) % ERASE_SIZE:
        raise ValueError("B-slot image size is invalid")
    if len(rootfs) < 48 or rootfs[:4] != b"hsqs":
        raise ValueError("rootfs is not a SquashFS image")
    used = struct.unpack_from("<Q", rootfs, 40)[0]
    if not 48 <= used <= len(rootfs):
        raise ValueError("invalid SquashFS bytes_used")
    if image[HDR2_OFFSET:HDR2_OFFSET + 4] != b"HDR2" or \
            image[HDR2_OFFSET + 0x5c:HDR2_OFFSET + 0x64] != b"HL202-DU":
        raise ValueError("invalid HDR2 header or model")
    length, checksum = struct.unpack_from("<II", image, HDR2_OFFSET + 8)
    if length < 0x100 + 40 or FIT_OFFSET + length - 0x100 > len(image):
        raise ValueError("invalid HDR2 length")
    if struct.unpack_from("<Q", image, 0xa0)[0] != length:
        raise ValueError("header length fields differ")
    if struct.unpack_from("<I", image, HDR2_OFFSET + 0x54)[0] != len(rootfs):
        raise ValueError("header rootfs length differs")
    fit_end = FIT_OFFSET + length - 0x100
    fit = bytes(image[FIT_OFFSET:fit_end])
    if struct.unpack_from(">II", fit) != (0xd00dfeed, len(fit)):
        raise ValueError("invalid inline FIT header")
    if zlib.crc32(fit) ^ 0xffffffff != checksum:
        raise ValueError("HDR2 FIT checksum mismatch")
    check_fit(fit, rootfs)
    rootfs_offset = align(fit_end)
    rootfs_end = rootfs_offset + len(rootfs)
    if align(rootfs_end) != len(image):
        raise ValueError("unexpected external rootfs extent")
    if image[fit_end:rootfs_offset] != b"\xff" * (rootfs_offset - fit_end):
        raise ValueError("FIT padding is not erased")
    if image[rootfs_offset:rootfs_end] != rootfs:
        raise ValueError("external rootfs differs from build input")
    if image[rootfs_end:] != b"\xff" * (len(image) - rootfs_end):
        raise ValueError("rootfs padding is not erased")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("usage: hl202-check-image.py IMAGE ROOTFS")
    try:
        check(Path(sys.argv[1]).read_bytes(), Path(sys.argv[2]).read_bytes())
    except (OSError, ValueError, struct.error) as error:
        sys.exit(f"hl202-check-image: {error}")
