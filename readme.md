## Description
This is an example program for using code generators.

The topic of this example is a RPC service that will provide cryptographic operations:
- key generation (the service shall keep private keys inside)
- encryption
- decryption
- signing
- signature verification

The program consists of:
- RPC Framework
- Kode Generator for RPC Framework that will provide serialization and deserialization of interface data.

- Crypto service
- Crypto Client

## Dev guide
Programming language = python
Use Virtual Env and pip for package management.
Each module shall be in a separate directory.
Interface definition in json file format.
Use black for formating
Use pylint for linting
Use pytest for testing




