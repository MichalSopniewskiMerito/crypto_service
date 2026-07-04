"""Tests for serializer module."""

import pytest
import sys
import os

# Add serdes root to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from rpc_framework import Serializer, Deserializer


def test_serialize_deserialize_dict():
    """Test serialization of dict."""
    data = {"name": "test", "value": 42}
    serialized = Serializer.serialize(data)
    deserialized = Deserializer.deserialize(serialized)
    assert deserialized == data


def test_serialize_bytes():
    """Test serialization of bytes."""
    data = b"hello world"
    serialized = Serializer.serialize_bytes(data)
    deserialized = Deserializer.deserialize_bytes(serialized)
    assert deserialized == data


def test_empty_dict():
    """Test empty dict serialization."""
    data = {}
    serialized = Serializer.serialize(data)
    deserialized = Deserializer.deserialize(serialized)
    assert deserialized == data


def test_complex_dict():
    """Test complex dict serialization."""
    data = {"nested": {"key": "value"}, "list": [1, 2, 3], "bool": True}
    serialized = Serializer.serialize(data)
    deserialized = Deserializer.deserialize(serialized)
    assert deserialized == data
