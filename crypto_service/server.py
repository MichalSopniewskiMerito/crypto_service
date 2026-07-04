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

def main():
    """Start crypto service server with generated serializers."""

    service = CryptoService()
    server = RPCServer(host="localhost", port=5000)

    # Register methods WITHOUT serializers for now - use JSON mode
    server.register("generate_key", service.generate_key)
    server.register("encrypt", service.encrypt)
    server.register("decrypt", service.decrypt)
    server.register("sign", service.sign)
    server.register("verify", service.verify)

    server.serve()


if __name__ == "__main__":
    main()
