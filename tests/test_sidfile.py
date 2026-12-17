"""SidFile: parse then write gives the same bytes, for every header version and layout."""

import os
import random
from pathlib import Path

import pytest

from pypsid import SidFile, SidFormatError, write_psid

from .helpers import build_psid, build_psid_embedded_load

HVSC = Path(os.environ.get("PYPSID_HVSC", "/scratch/datasets/hvsc"))


def _v1(image, load, name):
    """A v1 file: the 0x76-byte header, no flags."""
    v2 = bytearray(build_psid(image, load, version=1, name=name))
    v2[6:8] = (0x76).to_bytes(2, "big")
    return bytes(v2[:0x76] + v2[0x7C:])


CASES = {
    "v1": _v1(b"\x60", 0x1000, "One"),
    "v2": build_psid(b"\xea\x60", 0xC000, flags=0x14, name="N" * 32, author="A" * 32),
    "v3": build_psid(b"\x60", 0x1000, version=3, flags=0x5A, second_sid=0x42),
    "embedded": build_psid_embedded_load(b"\xa9\x00\x60", 0x0801, released="1987 Me"),
    "rsid": build_psid(b"\x60", 0x0801, init=0, play=0, magic=b"RSID", version=3),
    "relocating": write_psid(
        load=0x1000,
        init=0x1000,
        play=0x1003,
        image=b"\x60" * 4,
        start_page=0xC0,
        page_length=0x10,
        speed=0xFFFFFFFF,
        songs=40,
    ),
    "v4": write_psid(
        load=0x1000,
        init=0,
        play=0,
        image=b"\x60",
        version=4,
        second_sid=0x42,
        third_sid=0xE0,
        flags=0x3FC,
    ),
    "v5": write_psid(
        load=0x1000,
        init=0,
        play=0,
        image=b"\x60",
        version=5,
        songs=2,
        song_lengths=(1500, 61001),
        name="A long name " * 4,
        author="B",
        released="C",
    ),
}


@pytest.mark.parametrize("name", sorted(CASES))
def test_round_trip_is_byte_identical(name):
    data = CASES[name]
    sid = SidFile.parse(data)
    assert sid.to_bytes() == data
    assert sid.header.replace().to_bytes() == data[: sid.header.data_offset]


def test_image_and_load_address():
    sid = SidFile.parse(CASES["embedded"])
    assert sid.load_address == 0x0801 and sid.image == b"\xa9\x00\x60"
    assert sid.payload == b"\x01\x08\xa9\x00\x60"
    reloc = SidFile.parse(CASES["relocating"]).header
    assert (reloc.start_page, reloc.page_length) == (0xC0, 0x10)
    assert reloc.cia_speed(39) and reloc.version == 2
    assert SidFile.parse(CASES["v1"]).header.flags == 0


def test_refuses_what_is_no_sid_file():
    with pytest.raises(SidFormatError):
        SidFile.parse(b"PSID")
    with pytest.raises(SidFormatError, match="magic"):
        SidFile.parse(b"PRG!" + bytes(0x80))


def test_hvsc_round_trips():
    """A local check: a sample of HVSC rewrites byte for byte (tools/hvsc_roundtrip.py
    covers all of it)."""
    tunes = sorted((HVSC / "C64Music" / "MUSICIANS" / "H").rglob("*.sid"))
    if not tunes:
        pytest.skip("HVSC absent")
    for path in random.Random(3).sample(tunes, 200):
        data = path.read_bytes()
        assert SidFile.parse(data).to_bytes() == data, path
