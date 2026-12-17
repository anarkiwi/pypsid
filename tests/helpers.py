"""Synthetic PSID/RSID builders for the tests: headers packed field by field."""

import struct

DATA_OFFSET = 0x7C


def build_psid(
    image,
    load,
    init=None,
    play=None,
    version=2,
    songs=1,
    start_song=1,
    name="",
    author="",
    released="",
    flags=0,
    magic=b"PSID",
    second_sid=0,
    data_offset=DATA_OFFSET,
    speed=0,
):
    """Assemble a PSID/RSID container around ``image`` bytes."""
    hdr = bytearray(data_offset)
    hdr[0:4] = magic
    struct.pack_into(">H", hdr, 0x04, version)
    struct.pack_into(">H", hdr, 0x06, data_offset)
    struct.pack_into(">H", hdr, 0x08, load)
    struct.pack_into(">H", hdr, 0x0A, load if init is None else init)
    struct.pack_into(">H", hdr, 0x0C, load if play is None else play)
    struct.pack_into(">H", hdr, 0x0E, songs)
    struct.pack_into(">H", hdr, 0x10, start_song)
    struct.pack_into(">I", hdr, 0x12, speed)
    hdr[0x16 : 0x16 + len(name)] = name.encode("latin-1")
    hdr[0x36 : 0x36 + len(author)] = author.encode("latin-1")
    hdr[0x56 : 0x56 + len(released)] = released.encode("latin-1")
    struct.pack_into(">H", hdr, 0x76, flags)
    if data_offset > 0x7A:
        hdr[0x7A] = second_sid
    return bytes(hdr) + bytes(image)


def build_psid_embedded_load(image, load, **kwargs):
    """PSID with header loadAddress=0 and the load address embedded in data."""
    body = bytes([load & 0xFF, load >> 8]) + bytes(image)
    return build_psid(body, load=0, **kwargs)
