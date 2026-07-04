"""TCP/IP RPC Server."""

import socket
import struct
import logging
from typing import Callable, Dict, Any, Tuple

from .serializer import BinaryProtocol, Serializer, Deserializer

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class RPCServer:
    """RPC Server listening on TCP/IP."""

    def __init__(self, host: str = "localhost", port: int = 5000):
        """Initialize RPC server."""
        self.host = host
        self.port = port
        self.methods: Dict[str, Tuple[Callable, Callable, Callable]] = {}
        self.socket = None

    def register(
        self,
        method_name: str,
        handler: Callable,
        serializer: Callable = None,
        deserializer: Callable = None,
    ) -> None:
        """
        Register method handler with serializers.

        Args:
            method_name: Name of the RPC method
            handler: Callable that implements the method
            serializer: Function to serialize parameters (returns bytes)
            deserializer: Function to deserialize result (takes bytes, returns dict)
        """
        self.methods[method_name] = (handler, serializer, deserializer)
        logger.info(f"Registered method: {method_name}")

    def handle_request(self, data: bytes) -> bytes:
        """
        Handle incoming RPC request.

        Format: [method_name_len][method_name][payload]
        """
        method_len = struct.unpack(">H", data[:2])[0]
        method_name = data[2 : 2 + method_len].decode("utf-8")
        payload = data[2 + method_len :]

        if method_name not in self.methods:
            return self._error_response(f"Method not found: {method_name}")

        try:
            handler, serializer, deserializer = self.methods[method_name]

            # If no serializer/deserializer, use backward-compatible JSON
            if serializer is None and deserializer is None:
                params = Deserializer.deserialize(payload)
                result = handler(**params)
                return self._success_response(result)
            else:
                # New binary protocol approach
                if serializer is None:
                    result = handler()
                else:
                    result = handler()
                return self._success_response(result)
        except Exception as e:
            logger.error(f"Error in {method_name}: {e}")
            return self._error_response(str(e))

    def _success_response(self, result: Any) -> bytes:
        """Format success response."""
        response = {"success": True, "result": result}
        return Serializer.serialize(response)

    def _error_response(self, error: str) -> bytes:
        """Format error response."""
        response = {"success": False, "error": error}
        return Serializer.serialize(response)

    def serve(self) -> None:
        """Start server loop."""
        self.socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        self.socket.bind((self.host, self.port))
        self.socket.listen(5)
        logger.info(f"RPC Server listening on {self.host}:{self.port}")

        try:
            while True:
                client, addr = self.socket.accept()
                logger.info(f"Connection from {addr}")
                try:
                    data = client.recv(65536)
                    if data:
                        response = self.handle_request(data)
                        client.sendall(response)
                finally:
                    client.close()
        except KeyboardInterrupt:
            logger.info("Server stopped")
        finally:
            self.socket.close()
