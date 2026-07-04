"""Serialization and deserialization utilities - low level binary protocol."""

import struct
import base64
import json
from typing import Any, Dict


class BinaryProtocol:
    """Low-level binary serialization protocol."""

    @staticmethod
    def write_bytes(data: bytes) -> bytes:
        """Write bytes with 4-byte length prefix."""
        length = struct.pack(">I", len(data))
        return length + data

    @staticmethod
    def read_bytes(data: bytes, offset: int = 0) -> tuple:
        """Read bytes and return (value, new_offset)."""
        if len(data) - offset < 4:
            raise ValueError("Data too short")
        length = struct.unpack(">I", data[offset : offset + 4])[0]
        value = data[offset + 4 : offset + 4 + length]
        return value, offset + 4 + length

    @staticmethod
    def write_string(s: str) -> bytes:
        """Write string as UTF-8 bytes."""
        return BinaryProtocol.write_bytes(s.encode("utf-8"))

    @staticmethod
    def read_string(data: bytes, offset: int = 0) -> tuple:
        """Read string and return (value, new_offset)."""
        value, offset = BinaryProtocol.read_bytes(data, offset)
        return value.decode("utf-8"), offset

    @staticmethod
    def write_int(n: int) -> bytes:
        """Write 4-byte integer."""
        return struct.pack(">i", n)

    @staticmethod
    def read_int(data: bytes, offset: int = 0) -> tuple:
        """Read integer and return (value, new_offset)."""
        if len(data) - offset < 4:
            raise ValueError("Data too short")
        value = struct.unpack(">i", data[offset : offset + 4])[0]
        return value, offset + 4

    @staticmethod
    def write_bool(b: bool) -> bytes:
        """Write boolean as 1 byte."""
        return bytes([1 if b else 0])

    @staticmethod
    def read_bool(data: bytes, offset: int = 0) -> tuple:
        """Read boolean and return (value, new_offset)."""
        if len(data) - offset < 1:
            raise ValueError("Data too short")
        value = data[offset] != 0
        return value, offset + 1

    @staticmethod
    def encode_b64(data: bytes) -> str:
        """Encode bytes to base64 string."""
        return base64.b64encode(data).decode("utf-8")

    @staticmethod
    def decode_b64(s: str) -> bytes:
        """Decode base64 string to bytes."""
        return base64.b64decode(s.encode("utf-8"))


# Backward compatibility layer for crypto service
class BytesEncoder(json.JSONEncoder):
    """Custom JSON encoder for bytes objects."""

    def default(self, obj):
        """Encode bytes as base64."""
        if isinstance(obj, bytes):
            return {"__bytes__": True, "data": base64.b64encode(obj).decode("utf-8")}
        return super().default(obj)


class Serializer:
    """Backward-compatible serializer for dict-based RPC."""

    @staticmethod
    def serialize(data: Dict[str, Any]) -> bytes:
        """Serialize dict to binary with JSON."""
        json_str = json.dumps(data, cls=BytesEncoder)
        json_bytes = json_str.encode("utf-8")
        length = struct.pack(">I", len(json_bytes))
        return length + json_bytes


class Deserializer:
    """Backward-compatible deserializer for dict-based RPC."""

    @staticmethod
    def _decode_bytes(obj):
        """Recursively decode base64 bytes objects."""
        if isinstance(obj, dict):
            if obj.get("__bytes__"):
                return base64.b64decode(obj["data"])
            return {k: Deserializer._decode_bytes(v) for k, v in obj.items()}
        elif isinstance(obj, list):
            return [Deserializer._decode_bytes(item) for item in obj]
        return obj

    @staticmethod
    def deserialize(data: bytes) -> Dict[str, Any]:
        """Deserialize binary to dict."""
        if len(data) < 4:
            raise ValueError("Data too short for deserialization")
        length = struct.unpack(">I", data[:4])[0]
        json_bytes = data[4 : 4 + length]
        json_str = json_bytes.decode("utf-8")
        obj = json.loads(json_str)
        return Deserializer._decode_bytes(obj)

