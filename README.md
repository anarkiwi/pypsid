# pypsid

Read, write and check PSID/RSID (`.sid`) files, the C64 music container HVSC uses.
Supports header versions 1 to 5: clock and SID-model flags, second and third SID
addresses, v5 multi-SID layouts, metadata and song-length tables, relocation pages, and
load addresses held in the header or embedded in the data. Pure Python, with no
dependencies.

```sh
pip install pypsid
```

```python
from pypsid import SidFile, write_psid

sid = SidFile.parse(open("tune.sid", "rb").read())
sid.header.name, sid.header.init_address, sid.load_address, sid.image
assert sid.to_bytes() == open("tune.sid", "rb").read()

data = write_psid(load=0x1000, init=0x1000, play=0x1003, image=code, name="Tune")
```

A malformed file raises `pypsid.SidFormatError` (a `ValueError`).

- [docs/api.md](docs/api.md): the API.
- [docs/format.md](docs/format.md): the header fields and how pypsid checks them.

## Development

```sh
pip install -e ".[dev]"
black --check pypsid tests tools && pylint pypsid tests tools && pysayme check
pytest -n auto --cov=pypsid --cov-fail-under=85
python tools/hvsc_roundtrip.py /path/to/hvsc   # every HVSC file rewrites byte for byte
```
