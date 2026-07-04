"""Serialization and deserialization utilities."""

import json
import struct
import base64
from typing import Any, Dict, Union


class BytesEncoder(json.JSONEncoder):
    """Custom JSON encoder for bytes objects."""

    def default(self, obj):
        """Encode bytes as base64."""
        if isinstance(obj, bytes):
            return {"__bytes__": True, "data": base64.b64encode(obj).decode("utf-8")}
        return super().default(obj)


class Serializer:
    """Serialize Python objects to binary format."""

    @staticmethod
    def serialize(data: Dict[str, Any]) -> bytes:
        """
        Serialize dict to binary.

        Format: [4-byte length][json payload]
        """
        json_str = json.dumps(data, cls=BytesEncoder)
        json_bytes = json_str.encode("utf-8")
        length = struct.pack(">I", len(json_bytes))
        return length + json_bytes

    @staticmethod
    def serialize_bytes(data: bytes) -> bytes:
        """Serialize bytes object with length prefix."""
        length = struct.pack(">I", len(data))
        return length + data


class Deserializer:
    """Deserialize binary data to Python objects."""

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
        """
        Deserialize binary to dict.

        Expects: [4-byte length][json payload]
        """
        if len(data) < 4:
            raise ValueError("Data too short for deserialization")
        length = struct.unpack(">I", data[:4])[0]
        json_bytes = data[4 : 4 + length]
        json_str = json_bytes.decode("utf-8")
        obj = json.loads(json_str)
        return Deserializer._decode_bytes(obj)

    @staticmethod
    def deserialize_bytes(data: bytes) -> bytes:
        """Deserialize bytes object with length prefix."""
        if len(data) < 4:
            raise ValueError("Data too short for deserialization")
        length = struct.unpack(">I", data[:4])[0]
        return data[4 : 4 + length]
