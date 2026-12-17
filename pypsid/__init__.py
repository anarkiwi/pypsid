"""pypsid: read, write and check PSID/RSID (``.sid``) files."""

from .errors import SidFormatError
from .header import (
    FLAG_FM_OPL,
    FLAG_SONG_LENGTHS,
    PSID_MAGIC,
    RSID_MAGIC,
    SidHeader,
    decode_cstr,
    decode_song_lengths,
    decode_v5_metadata,
    encode_cstr,
    encode_song_lengths,
    encode_v5_metadata,
    pack_multi_sid_config,
    parse_sid_header,
    v5_sid_addresses,
    valid_sid_address_byte,
    write_psid,
)
from .panning import MAX_SIDS, PanLayout, PanMode, panning_from_flags, sid_panning
from .sidfile import SidFile

__all__ = [
    "FLAG_FM_OPL",
    "FLAG_SONG_LENGTHS",
    "MAX_SIDS",
    "PSID_MAGIC",
    "RSID_MAGIC",
    "PanLayout",
    "PanMode",
    "SidFile",
    "SidFormatError",
    "SidHeader",
    "decode_cstr",
    "decode_song_lengths",
    "decode_v5_metadata",
    "encode_cstr",
    "encode_song_lengths",
    "encode_v5_metadata",
    "pack_multi_sid_config",
    "panning_from_flags",
    "parse_sid_header",
    "sid_panning",
    "v5_sid_addresses",
    "valid_sid_address_byte",
    "write_psid",
]
