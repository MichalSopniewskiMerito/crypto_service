"""TCP/IP RPC Client."""

import socket
import struct
from typing import Any, Dict

from .serializer import Serializer, Deserializer


class RPCClient:
    """RPC Client for communication with server."""

    def __init__(self, host: str = "localhost", port: int = 5000):
        """Initialize RPC client."""
        self.host = host
        self.port = port

    def call(self, method_name: str, **kwargs) -> Dict[str, Any]:
        """
        Call RPC method.

        Returns: {"success": bool, "result": Any or "error": str}
        """
        payload = Serializer.serialize(kwargs)
        request = self._build_request(method_name, payload)

        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.connect((self.host, self.port))
            sock.sendall(request)
            response = sock.recv(65536)
            sock.close()
            return Deserializer.deserialize(response)
        except Exception as e:
            return {"success": False, "error": str(e)}

    def _build_request(self, method_name: str, payload: bytes) -> bytes:
        """Build request with method name and payload."""
        method_bytes = method_name.encode("utf-8")
        method_len = struct.pack(">H", len(method_bytes))
        return method_len + method_bytes + payload
