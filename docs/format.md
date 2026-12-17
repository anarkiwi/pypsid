# The format

The header is big-endian
([SID_file_format.txt](https://www.hvsc.c64.org/download/C64Music/DOCUMENTS/SID_file_format.txt)).

| Offset | Field | Versions |
|---|---|---|
| `+00` | magic `PSID` or `RSID` | all |
| `+04` | version, data offset | all |
| `+08` | load, init and play addresses | all |
| `+0E` | songs, start song, speed bits | all |
| `+16` | name, author, released: 32 latin-1 bytes each, NUL-padded (v5: one 96-byte variable area) | all |
| `+76` | flags: player, C64 compatibility, clock, SID models, v5 song lengths and FM OPL | 2+ |
| `+78` | relocation start page and page count | 2+ |
| `+7A` | second and third SID address bytes (v5: multi-SID config and start) | 3+ |

A load address of 0 means the data starts with the load address as a little-endian word.
A v5 file whose flag bit 10 is set ends with one 4-byte BCD length per song.

`parse_sid_header` refuses a wrong magic, a truncated header, a data offset past the end
of the file, a song-length table overlapping the header, and a v5 SID layout the spec
doesn't allow. `write_psid` refuses strings that don't fit, a magic other than PSID/RSID,
and song lengths without a v5 header or with a count other than one per song.
Parsing and writing every HVSC file gives back the same bytes
(`tools/hvsc_roundtrip.py`).
