# Crypto Service - Serialization/Deserialization Framework

Complete RPC framework with code generator for cryptographic operations.

## Structure

```
serdes/
├── rpc_framework/          # RPC Framework
│   ├── serializer.py       # Binary serialization
│   ├── rpc_server.py       # TCP/IP RPC server
│   ├── rpc_client.py       # TCP/IP RPC client
│   └── __init__.py
├── codegen/                # Code Generator
│   ├── generator.py        # Generate client/handler/docs
│   ├── example_generate.py # Generator demo
│   └── __init__.py
├── crypto_service/         # Crypto Service
│   ├── service.py          # Service implementation
│   ├── server.py           # Server startup
│   └── __init__.py
├── crypto_client/          # Crypto Client
│   ├── client.py           # Client wrapper
│   ├── example_usage.py    # Usage example
│   └── __init__.py
├── tests/                  # Unit tests
│   ├── test_serializer.py
│   ├── test_crypto.py
│   └── __init__.py
├── interface.json          # Service definition
├── requirements.txt        # Dependencies
└── readme.md               # This file
```

## Setup

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Running Tests

```bash
cd tests
pytest -v
```

## Using Code Generator

```bash
cd codegen
python example_generate.py
# Creates: generated_client.py, handler_stubs.py, API_DOCS.md
```

## Running Service

Terminal 1 - Start server:
```bash
cd crypto_service
python server.py
```

Terminal 2 - Run client:
```bash
cd crypto_client
python example_usage.py
```

## Interface Definition (interface.json)

Service supports:
- `generate_key(key_size)` - Generate RSA key pair
- `encrypt(key_id, plaintext)` - Encrypt with public key
- `decrypt(key_id, ciphertext)` - Decrypt with private key
- `sign(key_id, data)` - Sign with private key
- `verify(key_id, data, signature)` - Verify signature

## RPC Protocol

Request format:
```
[2-byte method_name_length][method_name][serialized_params]
```

Response format:
```
[serialized_response]
Response: {"success": bool, "result": {...}} or {"success": false, "error": "..."}
```

## Code Quality

Format with black:
```bash
black .
```

Lint with pylint:
```bash
pylint rpc_framework crypto_service crypto_client codegen
```

## Example Usage

```python
from crypto_client import CryptoClient

client = CryptoClient("localhost", 5000)

# Generate key
result = client.generate_key(2048)
key_id = result["result"]["key_id"]

# Encrypt
enc_result = client.encrypt(key_id, b"secret")
ciphertext = enc_result["result"]["ciphertext"]

# Decrypt
dec_result = client.decrypt(key_id, ciphertext)
plaintext = dec_result["result"]["plaintext"]
```
