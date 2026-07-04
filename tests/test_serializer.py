"""Tests for binary protocol."""

import pytest
import sys
import os

# Add serdes root to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from rpc_framework import BinaryProtocol

def test_write_read_bytes():
    """Test bytes serialization."""
    original = b"hello world"
    serialized = BinaryProtocol.write_bytes(original)
    deserialized, _ = BinaryProtocol.read_bytes(serialized)
    assert deserialized == original


def test_write_read_string():
    """Test string serialization."""
    original = "hello world"
    serialized = BinaryProtocol.write_string(original)
    deserialized, _ = BinaryProtocol.read_string(serialized)
    assert deserialized == original


def test_write_read_int():
    """Test integer serialization."""
    original = 42
    serialized = BinaryProtocol.write_int(original)
    deserialized, _ = BinaryProtocol.read_int(serialized)
    assert deserialized == original


def test_write_read_bool():
    """Test boolean serialization."""
    assert BinaryProtocol.read_bool(BinaryProtocol.write_bool(True))[0] is True
    assert BinaryProtocol.read_bool(BinaryProtocol.write_bool(False))[0] is False


def test_base64_encode_decode():
    """Test base64 encoding/decoding."""
    original = b"secret data"
    encoded = BinaryProtocol.encode_b64(original)
    decoded = BinaryProtocol.decode_b64(encoded)
    assert decoded == original


def test_offset_tracking():
    """Test offset tracking with multiple reads."""
    data = b""
    data += BinaryProtocol.write_int(10)
    data += BinaryProtocol.write_string("test")
    data += BinaryProtocol.write_bool(True)

    val1, offset = BinaryProtocol.read_int(data, 0)
    assert val1 == 10
    assert offset == 4

    val2, offset = BinaryProtocol.read_string(data, offset)
    assert val2 == "test"

    val3, offset = BinaryProtocol.read_bool(data, offset)
    assert val3 is True
