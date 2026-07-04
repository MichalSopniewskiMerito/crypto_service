"""TCP/IP RPC Client."""

import socket
import struct
import json
from typing import Any, Dict, Callable

from .serializer import BinaryProtocol, Deserializer, Serializer

class RPCClient:
    """RPC Client for communication with server."""

    def __init__(self, host: str = "localhost", port: int = 5000):
        """Initialize RPC client."""
        self.host = host
        self.port = port

    def call(
        self,
        method_name: str,
        serializer: Callable = None,
        deserializer: Callable = None,
        **kwargs,
    ) -> Any:
        """
        Call RPC method.

        Args:
            method_name: Name of remote method
            serializer: Function to serialize parameters
            deserializer: Function to deserialize result
            **kwargs: Method arguments

        Returns: Deserialized result or error dict
        """

        if serializer is not None:
            payload = serializer(**kwargs)
        else:
            # Use backward-compatible serializer for JSON parameters
            payload = Serializer.serialize(kwargs)

        request = self._build_request(method_name, payload)

        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.connect((self.host, self.port))
            sock.sendall(request)
            response = sock.recv(65536)
            sock.close()

            # Response is [length][data]
            if len(response) < 4:
                return {"error": "Invalid response"}

            if deserializer is not None:
                return deserializer(response)

            # Use backward-compatible deserializer for JSON responses
            result = Deserializer.deserialize(response)
            return result
        except Exception as e:
            return {"error": str(e)}

    def _build_request(self, method_name: str, payload: bytes) -> bytes:
        """Build request with method name and payload."""
        method_bytes = method_name.encode("utf-8")
        method_len = struct.pack(">H", len(method_bytes))
        return method_len + method_bytes + payload
