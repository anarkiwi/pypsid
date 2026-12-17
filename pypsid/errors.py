"""The error a malformed SID file raises."""


class SidFormatError(ValueError):
    """The data is not a PSID/RSID file, is truncated, or its fields are inconsistent."""
