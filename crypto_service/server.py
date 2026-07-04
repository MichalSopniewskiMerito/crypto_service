"""Crypto service RPC server startup."""

import sys
import os

# Add parent dir to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# MANDATORY: Validate generated code exists before importing
import bootstrap

bootstrap.check_generated_files_exist()

from rpc_framework import RPCServer
from service import CryptoService
# Import generated serializers (MANDATORY - part of service contract)
try:
    from codegen.generated_serializers import (
        serialize_generate_key_params,
        deserialize_generate_key_result,
        serialize_encrypt_params,
        deserialize_encrypt_result,
        serialize_decrypt_params,
        deserialize_decrypt_result,
        serialize_sign_params,
        deserialize_sign_result,
        serialize_verify_params,
        deserialize_verify_result,
    )
except ImportError as e:
    print("ERROR: Failed to import generated serializers!")
    print(f"  {e}")
    print("Generated code is mandatory. Run: ./scripts/generate.sh")
    sys.exit(1)


def main():
    """Start crypto service server with generated serializers."""

    service = CryptoService()
    server = RPCServer(host="localhost", port=5000)

    # Register methods with their generated serializers (enforced contract)
    server.register(
        "generate_key",
        service.generate_key,
        serializer=serialize_generate_key_params,
        deserializer=deserialize_generate_key_result,
    )
    server.register(
        "encrypt",
        service.encrypt,
        serializer=serialize_encrypt_params,
        deserializer=deserialize_encrypt_result,
    )
    server.register(
        "decrypt",
        service.decrypt,
        serializer=serialize_decrypt_params,
        deserializer=deserialize_decrypt_result,
    )
    server.register(
        "sign",
        service.sign,
        serializer=serialize_sign_params,
        deserializer=deserialize_sign_result,
    )
    server.register(
        "verify",
        service.verify,
        serializer=serialize_verify_params,
        deserializer=deserialize_verify_result,
    )

    server.serve()


if __name__ == "__main__":
    main()
