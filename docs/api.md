# API

| Name | |
|---|---|
| `SidFile.parse(data)` | a whole file: `header`, `payload` (after the header, an embedded load address included, the v5 song-length table excluded), `load_address`, `image`, `to_bytes()` |
| `parse_sid_header(data)` | the `SidHeader` of a file's bytes |
| `SidHeader` | the header fields: `magic`, `version`, `data_offset`, `load_address` (raw), `real_load_address`, `data_start`, `init_address`, `play_address`, `songs`, `start_song`, `speed`, `name`, `author`, `released`, `flags`, `start_page`, `page_length`, `second_sid`, `third_sid`, `song_lengths`; derived `is_psid`, `is_rsid`, `is_basic`, `is_ntsc`, `cia_speed(song)`, `sid_addresses`, `sid_model_codes`, `is_multi_sid`, `sid_panning`, `fm_opl`; `replace(**fields)`, `to_bytes()` |
| `write_psid(load=, init=, play=, image=, ...)` | a new file's bytes: `kind` `"PSID"`/`"RSID"`, `version`, `flags`, `songs`, `start_song`, `speed`, strings, `embed_load` (the load address as the data's first word), `second_sid`/`third_sid`, `start_page`/`page_length`, v5 `song_lengths`; the result is checked by parsing it |
| `PSID_MAGIC`, `RSID_MAGIC` | the magic bytes |
| `encode_cstr`, `decode_cstr` | the fixed 32-byte latin-1 string fields |
| `encode_v5_metadata`, `decode_v5_metadata` | the v5 variable-length string area |
| `encode_song_lengths`, `decode_song_lengths` | the v5 song-length table (milliseconds) |
| `pack_multi_sid_config`, `v5_sid_addresses`, `valid_sid_address_byte` | SID address encodings |
| `sid_panning`, `panning_from_flags`, `PanLayout`, `PanMode`, `MAX_SIDS` | the v5 panning of each SID |
| `SidFormatError` | a malformed file, or fields the format can't hold |
