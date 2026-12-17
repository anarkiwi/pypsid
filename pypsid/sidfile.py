"""A whole SID file: its header, the C64 payload and any v5 song-length table."""

from __future__ import annotations

from dataclasses import dataclass

from .header import SidHeader, parse_sid_header


@dataclass(frozen=True)
class SidFile:
    """A parsed ``.sid``: :attr:`header`, :attr:`payload` (the bytes after the header,
    an embedded load address included, the song-length table excluded)."""

    header: SidHeader
    payload: bytes

    @classmethod
    def parse(cls, data: bytes) -> "SidFile":
        """The file ``data``; :class:`~pypsid.errors.SidFormatError` when malformed."""
        header = parse_sid_header(data)
        end = len(data) - header.trailer_size
        return cls(header, bytes(data[header.data_offset : end]))

    @property
    def load_address(self) -> int:
        """The C64 address the image loads at."""
        return self.header.real_load_address

    @property
    def image(self) -> bytes:
        """The C64 memory image, from :attr:`load_address` on."""
        skip = self.header.data_start - self.header.data_offset
        return self.payload[skip:]

    def to_bytes(self) -> bytes:
        """The file's bytes: header, payload, song-length table."""
        return self.header.to_bytes() + self.payload + self.header.song_length_bytes()
