"""Example: Client usage."""

import sys
import os
import time

# Add serdes root to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# MANDATORY: Validate generated code exists before using client
import bootstrap

bootstrap.check_generated_files_exist()

from crypto_client import CryptoClient


def main():
    """Demonstrate crypto client."""
    client = CryptoClient(host="localhost", port=5000)

    print("=== Crypto Service Demo ===\n")

    # Generate key
    print("1. Generating RSA-2048 key...")
    result = client.generate_key(2048)
    if result["success"]:
        key_id = result["result"]["key_id"]
        print(f"   Key ID: {key_id}")
        print(f"   Public Key: {result['result']['public_key'][:50]}...")
    else:
        print(f"   Error: {result['error']}")
        return

    # Encrypt
    print("\n2. Encrypting message...")
    plaintext = b"Secret financial data"
    result = client.encrypt(key_id, plaintext)
    if result["success"]:
        ciphertext = result["result"]["ciphertext"]
        print(f"   Original: {plaintext}")
        print(f"   Encrypted (first 50 bytes): {ciphertext[:50]}")
    else:
        print(f"   Error: {result['error']}")
        return

    # Decrypt
    print("\n3. Decrypting message...")
    result = client.decrypt(key_id, ciphertext)
    if result["success"]:
        decrypted = result["result"]["plaintext"]
        print(f"   Decrypted: {decrypted}")
        print(f"   Match: {decrypted == plaintext}")
    else:
        print(f"   Error: {result['error']}")
        return

    # Sign
    print("\n4. Signing document...")
    document = b"Important contract"
    result = client.sign(key_id, document)
    if result["success"]:
        signature = result["result"]["signature"]
        print(f"   Document: {document}")
        print(f"   Signature (first 50 bytes): {signature[:50]}")
    else:
        print(f"   Error: {result['error']}")
        return

    # Verify
    print("\n5. Verifying signature...")
    result = client.verify(key_id, document, signature)
    if result["success"]:
        valid = result["result"]["valid"]
        print(f"   Signature valid: {valid}")
    else:
        print(f"   Error: {result['error']}")

    # Verify wrong document
    print("\n6. Verifying with wrong document...")
    result = client.verify(key_id, b"Tampered contract", signature)
    if result["success"]:
        valid = result["result"]["valid"]
        print(f"   Signature valid: {valid}")
    else:
        print(f"   Error: {result['error']}")


if __name__ == "__main__":
    main()
