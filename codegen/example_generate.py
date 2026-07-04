"""Example: Generate code from interface."""

import sys
import os

# Add serdes root to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from codegen import CodeGenerator


def main():
    """Generate client, handler, and docs."""
    serdes_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    gen = CodeGenerator(os.path.join(serdes_root, "interface.json"))

    # Generate client code
    gen.generate_client("generated_client.py")
    print("Generated: generated_client.py")

    # Generate handler stubs
    gen.generate_server_handler("handler_stubs.py")
    print("Generated: handler_stubs.py")

    # Generate API docs
    gen.generate_docs("API_DOCS.md")
    print("Generated: API_DOCS.md")

    # Generate type-specific serializers
    gen.generate_serializers("generated_serializers.py")
    print("Generated: generated_serializers.py")


if __name__ == "__main__":
    main()
