"""Crypto client for RPC calls."""

import sys
import os

# Add serdes root to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from rpc_framework import RPCClient
from typing import Dict, Any


class CryptoClient:
    """High-level crypto client."""

    def __init__(self, host: str = "localhost", port: int = 5000):
        """Initialize client."""
        self.rpc = RPCClient(host, port)

    def generate_key(self, key_size: int = 2048) -> Dict[str, Any]:
        """Generate new key pair."""
        return self.rpc.call("generate_key", key_size=key_size)

    def encrypt(self, key_id: str, plaintext: bytes) -> Dict[str, Any]:
        """Encrypt data."""
        return self.rpc.call("encrypt", key_id=key_id, plaintext=plaintext)

    def decrypt(self, key_id: str, ciphertext: bytes) -> Dict[str, Any]:
        """Decrypt data."""
        return self.rpc.call("decrypt", key_id=key_id, ciphertext=ciphertext)

    def sign(self, key_id: str, data: bytes) -> Dict[str, Any]:
        """Sign data."""
        return self.rpc.call("sign", key_id=key_id, data=data)

    def verify(self, key_id: str, data: bytes, signature: bytes) -> Dict[str, Any]:
        """Verify signature."""
        return self.rpc.call("verify", key_id=key_id, data=data, signature=signature)
