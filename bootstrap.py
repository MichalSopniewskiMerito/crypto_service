"""Bootstrap: Validate that generated code exists before runtime."""

import sys
import os
from pathlib import Path


def check_generated_files_exist():
    """Verify all required generated files exist. Fail fast if not."""
    serdes_root = Path(__file__).parent
    codegen_dir = serdes_root / "codegen"
    
    required_files = [
        codegen_dir / "generated_client.py",
        codegen_dir / "generated_serializers.py",
        codegen_dir / "handler_stubs.py",
    ]
    
    missing = [f for f in required_files if not f.exists()]
    
    if missing:
        print("ERROR: Generated code is missing! Generated files are mandatory.")
        print("\nMissing files:")
        for f in missing:
            print(f"  - {f.relative_to(serdes_root)}")
        print("\nRun code generation:")
        print("  cd codegen && python3 example_generate.py")
        print("  OR: ./scripts/generate.sh")
        sys.exit(1)


if __name__ == "__main__":
    check_generated_files_exist()
    print("✓ All generated files present")
