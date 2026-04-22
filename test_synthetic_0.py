"""Regression test for header validation with trailing newlines.

Header values ending with a newline character must be rejected during
request preparation with an InvalidHeader exception, not silently
accepted and later rejected by Python's http.client with a ValueError.
"""

import pytest

from requests import Request
from requests.exceptions import InvalidHeader


class TestHeaderValidationRegression:
    """Verify that header validation correctly rejects values with
    trailing newline characters."""

    def test_header_value_trailing_newline_rejected(self):
        """A header value ending with '\\n' must raise InvalidHeader."""
        with pytest.raises(InvalidHeader):
            Request(
                "GET",
                "http://example.com",
                headers={"X-Custom": "value\n"},
            ).prepare()

    def test_header_value_bare_newline_rejected(self):
        """A header value consisting of just '\\n' must raise InvalidHeader."""
        with pytest.raises(InvalidHeader):
            Request(
                "GET",
                "http://example.com",
                headers={"X-Custom": "\n"},
            ).prepare()

    def test_header_value_bytes_trailing_newline_rejected(self):
        """A bytes header value ending with b'\\n' must raise InvalidHeader."""
        with pytest.raises(InvalidHeader):
            Request(
                "GET",
                "http://example.com",
                headers={"X-Custom": b"value\n"},
            ).prepare()
