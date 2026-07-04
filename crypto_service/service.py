"""Cryptographic service implementation."""

import uuid
from typing import Dict, Any
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.backends import default_backend


class CryptoService:
    """Crypto service with key storage."""

    def __init__(self):
        """Initialize service with empty key store."""
        self.private_keys: Dict[str, rsa.RSAPrivateKey] = {}
        self.public_keys: Dict[str, rsa.RSAPublicKey] = {}

    def generate_key(self, key_size: int = 2048) -> Dict[str, Any]:
        """
        Generate RSA key pair.

        Store private key internally, return public key.
        """
        if key_size not in [2048, 4096]:
            return {"status": "error", "error": "Key size must be 2048 or 4096"}

        try:
            private_key = rsa.generate_private_key(
                public_exponent=65537,
                key_size=key_size,
                backend=default_backend(),
            )
            public_key = private_key.public_key()

            key_id = str(uuid.uuid4())[:8]
            self.private_keys[key_id] = private_key
            self.public_keys[key_id] = public_key

            pub_pem = public_key.public_bytes(
                encoding=serialization.Encoding.PEM,
                format=serialization.PublicFormat.SubjectPublicKeyInfo,
            ).decode("utf-8")

            return {"key_id": key_id, "public_key": pub_pem, "status": "success"}
        except Exception as e:
            return {"status": "error", "error": str(e)}

    def encrypt(self, key_id: str, plaintext: bytes) -> Dict[str, Any]:
        """Encrypt data with public key."""
        if key_id not in self.public_keys:
            return {"status": "error", "error": f"Key {key_id} not found"}

        try:
            public_key = self.public_keys[key_id]
            ciphertext = public_key.encrypt(
                plaintext,
                padding.OAEP(
                    mgf=padding.MGF1(algorithm=hashes.SHA256()),
                    algorithm=hashes.SHA256(),
                    label=None,
                ),
            )
            return {"ciphertext": ciphertext, "status": "success"}
        except Exception as e:
            return {"status": "error", "error": str(e)}

    def decrypt(self, key_id: str, ciphertext: bytes) -> Dict[str, Any]:
        """Decrypt data with private key."""
        if key_id not in self.private_keys:
            return {"status": "error", "error": f"Key {key_id} not found"}

        try:
            private_key = self.private_keys[key_id]
            plaintext = private_key.decrypt(
                ciphertext,
                padding.OAEP(
                    mgf=padding.MGF1(algorithm=hashes.SHA256()),
                    algorithm=hashes.SHA256(),
                    label=None,
                ),
            )
            return {"plaintext": plaintext, "status": "success"}
        except Exception as e:
            return {"status": "error", "error": str(e)}

    def sign(self, key_id: str, data: bytes) -> Dict[str, Any]:
        """Sign data with private key."""
        if key_id not in self.private_keys:
            return {"status": "error", "error": f"Key {key_id} not found"}

        try:
            private_key = self.private_keys[key_id]
            signature = private_key.sign(
                data,
                padding.PSS(
                    mgf=padding.MGF1(hashes.SHA256()),
                    salt_length=padding.PSS.MAX_LENGTH,
                ),
                hashes.SHA256(),
            )
            return {"signature": signature, "status": "success"}
        except Exception as e:
            return {"status": "error", "error": str(e)}

    def verify(self, key_id: str, data: bytes, signature: bytes) -> Dict[str, Any]:
        """Verify signature with public key."""
        if key_id not in self.public_keys:
            return {
                "valid": False,
                "status": "error",
                "error": f"Key {key_id} not found",
            }

        try:
            public_key = self.public_keys[key_id]
            public_key.verify(
                signature,
                data,
                padding.PSS(
                    mgf=padding.MGF1(hashes.SHA256()),
                    salt_length=padding.PSS.MAX_LENGTH,
                ),
                hashes.SHA256(),
            )
            return {"valid": True, "status": "success"}
        except Exception:
            return {"valid": False, "status": "success"}
