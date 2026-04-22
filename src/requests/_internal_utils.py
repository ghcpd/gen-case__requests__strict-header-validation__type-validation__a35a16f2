"""
requests._internal_utils
~~~~~~~~~~~~~~

Provides utility functions that are consumed internally by Requests
which depend on extremely few external helpers (such as compat)
"""

import re

from .compat import builtin_str

# Standard header validation patterns — reject names/values containing
# reserved characters such as colons in names or CR/LF sequences in values.
_VALID_HEADER_NAME_RE_BYTE = re.compile(rb"^[^:\s][^:\r\n]*\Z")
_VALID_HEADER_NAME_RE_STR = re.compile(r"^[^:\s][^:\r\n]*\Z")
_VALID_HEADER_VALUE_RE_BYTE = re.compile(rb"^\S[^\r\n]*\Z|^\Z")
_VALID_HEADER_VALUE_RE_STR = re.compile(r"^\S[^\r\n]*\Z|^\Z")

# Strict header validation patterns — additionally reject any C0/C1 control
# characters (except HTAB in values, which RFC 7230 permits as optional
# whitespace). Use these when higher security assurance is desired.
_STRICT_HEADER_NAME_RE_BYTE = re.compile(rb"^[!#$%&'*+\-.^_`|~0-9A-Za-z]+\Z")
_STRICT_HEADER_NAME_RE_STR = re.compile(r"^[!#$%&'*+\-.^_`|~0-9A-Za-z]+\Z")
_STRICT_HEADER_VALUE_RE_BYTE = re.compile(
    rb"^[\x20-\x7E\x09][\x20-\x7E\x09]*\Z|^\Z"
)
_STRICT_HEADER_VALUE_RE_STR = re.compile(
    r"^[\x20-\x7e\x09][\x20-\x7e\x09]*\Z|^\Z"
)

_HEADER_VALIDATORS_STR = (_VALID_HEADER_NAME_RE_STR, _VALID_HEADER_VALUE_RE_STR)
_HEADER_VALIDATORS_BYTE = (_VALID_HEADER_NAME_RE_BYTE, _VALID_HEADER_VALUE_RE_BYTE)
_STRICT_HEADER_VALIDATORS_STR = (
    _STRICT_HEADER_NAME_RE_STR,
    _STRICT_HEADER_VALUE_RE_STR,
)
_STRICT_HEADER_VALIDATORS_BYTE = (
    _STRICT_HEADER_NAME_RE_BYTE,
    _STRICT_HEADER_VALUE_RE_BYTE,
)
HEADER_VALIDATORS = {
    bytes: _HEADER_VALIDATORS_BYTE,
    bytearray: _HEADER_VALIDATORS_BYTE,
    str: _HEADER_VALIDATORS_STR,
}
STRICT_HEADER_VALIDATORS = {
    bytes: _STRICT_HEADER_VALIDATORS_BYTE,
    bytearray: _STRICT_HEADER_VALIDATORS_BYTE,
    str: _STRICT_HEADER_VALIDATORS_STR,
}


def to_native_string(string, encoding="ascii"):
    """Given a string object, regardless of type, returns a representation of
    that string in the native string type, encoding and decoding where
    necessary. This assumes ASCII unless told otherwise.

    Also handles bytearray and memoryview objects by converting them to bytes
    before decoding.
    """
    if isinstance(string, builtin_str):
        out = string
    elif isinstance(string, (bytearray, memoryview)):
        out = bytes(string).decode(encoding)
    else:
        out = string.decode(encoding)

    return out


def unicode_is_ascii(u_string):
    """Determine if unicode string only contains ASCII characters.

    :param str u_string: unicode string to check. Must be unicode
        and not Python 2 `str`.
    :rtype: bool
    """
    assert isinstance(u_string, str)
    try:
        u_string.encode("ascii")
        return True
    except UnicodeEncodeError:
        return False
