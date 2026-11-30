#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-only

import importlib.util
import hashlib
import os
import struct
import unittest
import zlib
from pathlib import Path


SCRIPT = Path(__file__).resolve().parents[1] / "hl202-check-image.py"
spec = importlib.util.spec_from_file_location("hl202_check_image", SCRIPT)
checker = importlib.util.module_from_spec(spec)
spec.loader.exec_module(checker)


def fixture():
    rootfs = bytearray(64)
    rootfs[:4] = b"hsqs"
    struct.pack_into("<Q", rootfs, 40, len(rootfs))
    rootfs = bytes(rootfs)
    strings = bytearray()
    structure = bytearray()

    def word(value):
        structure.extend(struct.pack(">I", value))

    def pad():
        structure.extend(b"\0" * (-len(structure) % 4))

    def node(name):
        word(1)
        structure.extend(name.encode() + b"\0")
        pad()

    def prop(name, value):
        offset = len(strings)
        strings.extend(name.encode() + b"\0")
        word(3)
        word(len(value))
        word(offset)
        structure.extend(value)
        pad()

    node("")
    node("images")
    for name, kind, data in (("kernel@1", b"kernel\0", b"kernel"),
                             ("fdt@1", b"flat_dt\0", b"dtb")):
        node(name)
        prop("type", kind)
        prop("data", data)
        for index, algo, digest in ((1, b"crc32\0", struct.pack(">I", zlib.crc32(data))),
                                    (2, b"sha1\0", hashlib.sha1(data).digest())):
            node("hash-%d" % index)
            prop("algo", algo)
            prop("value", digest)
            word(2)
        word(2)
    node("filesystem@1")
    prop("data", rootfs)
    word(2)
    word(2)
    node("configurations")
    prop("default", b"conf@1\0")
    node("conf@1")
    prop("kernel", b"kernel@1\0")
    prop("fdt", b"fdt@1\0")
    word(2)
    word(2)
    word(2)
    word(9)
    struct_off = 56
    strings_off = struct_off + len(structure)
    total = strings_off + len(strings)
    fit = bytearray(struct.pack(">10I", 0xd00dfeed, total, struct_off, strings_off,
                                40, 17, 16, 0, len(strings), len(structure)))
    fit += b"\0" * 16 + structure + strings
    header = bytearray(checker.FIT_OFFSET)
    header[checker.HDR2_OFFSET:checker.HDR2_OFFSET + 4] = b"HDR2"
    header[checker.HDR2_OFFSET + 0x5c:checker.HDR2_OFFSET + 0x64] = b"HL202-DU"
    length = 0x100 + len(fit)
    struct.pack_into("<Q", header, 0xa0, length)
    struct.pack_into("<II", header, checker.HDR2_OFFSET + 8,
                     length, zlib.crc32(fit) ^ 0xffffffff)
    struct.pack_into("<I", header, checker.HDR2_OFFSET + 0x54, len(rootfs))
    image = header + fit
    image += b"\xff" * (checker.align(len(image)) - len(image))
    image += rootfs
    image += b"\xff" * (checker.align(len(image)) - len(image))
    return image, rootfs


class ImageTests(unittest.TestCase):
    def test_valid_and_corruptions(self):
        image, rootfs = fixture()
        checker.check(image, rootfs)
        for offset in (checker.HDR2_OFFSET, checker.FIT_OFFSET + 20,
                       checker.FIT_OFFSET + 104, checker.ERASE_SIZE + 8,
                       len(image) - 1):
            damaged = bytearray(image)
            damaged[offset] ^= 1
            with self.subTest(offset=offset), self.assertRaises(ValueError):
                checker.check(damaged, rootfs)

    def test_rejects_bad_lengths_and_different_rootfs(self):
        image, rootfs = fixture()
        for candidate in (image[:-1], image + b"\xff" * checker.ERASE_SIZE):
            with self.assertRaises(ValueError):
                checker.check(candidate, rootfs)
        altered = bytearray(rootfs)
        altered[-1] ^= 1
        with self.assertRaises(ValueError):
            checker.check(image, bytes(altered))

    def test_rejects_bad_fit_even_with_recomputed_hdr_crc(self):
        image, rootfs = fixture()
        fit_end = checker.FIT_OFFSET + struct.unpack_from(
            "<I", image, checker.HDR2_OFFSET + 8)[0] - 0x100
        for original, replacement in ((b"kernel\0", b"kernex\0"),
                                      (b"dtb\0", b"dtc\0"),
                                      (b"conf@1\0", b"conf@2\0")):
            damaged = bytearray(image)
            offset = damaged.index(original, checker.FIT_OFFSET, fit_end)
            damaged[offset:offset + len(original)] = replacement
            struct.pack_into("<I", damaged, checker.HDR2_OFFSET + 12,
                             zlib.crc32(damaged[checker.FIT_OFFSET:fit_end]) ^ 0xffffffff)
            with self.subTest(original=original), self.assertRaises(ValueError):
                checker.check(damaged, rootfs)

    @unittest.skipUnless(os.getenv("HL202_SLOT_IMAGE"), "no real image provided")
    def test_existing_slot_image(self):
        image = Path(os.environ["HL202_SLOT_IMAGE"]).read_bytes()
        length = struct.unpack_from("<I", image, checker.HDR2_OFFSET + 8)[0]
        rootfs_size = struct.unpack_from("<I", image, checker.HDR2_OFFSET + 0x54)[0]
        rootfs_offset = checker.align(checker.FIT_OFFSET + length - 0x100)
        checker.check(image, image[rootfs_offset:rootfs_offset + rootfs_size])


if __name__ == "__main__":
    unittest.main()
