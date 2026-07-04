"""Tests for crypto service."""

import pytest
import sys
import os

# Add serdes root to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from crypto_service import CryptoService


@pytest.fixture
def crypto():
    """Fixture for crypto service."""
    return CryptoService()


def test_generate_key(crypto):
    """Test key generation."""
    result = crypto.generate_key(2048)
    assert result["status"] == "success"
    assert "key_id" in result
    assert "public_key" in result
    assert result["public_key"].startswith("-----BEGIN PUBLIC KEY-----")


def test_generate_key_invalid_size(crypto):
    """Test key generation with invalid size."""
    result = crypto.generate_key(1024)
    assert result["status"] == "error"


def test_encrypt_decrypt(crypto):
    """Test encryption and decryption."""
    # Generate key
    gen_result = crypto.generate_key(2048)
    key_id = gen_result["key_id"]

    # Encrypt
    plaintext = b"secret message"
    enc_result = crypto.encrypt(key_id, plaintext)
    assert enc_result["status"] == "success"
    ciphertext = enc_result["ciphertext"]
    assert ciphertext != plaintext

    # Decrypt
    dec_result = crypto.decrypt(key_id, ciphertext)
    assert dec_result["status"] == "success"
    assert dec_result["plaintext"] == plaintext


def test_sign_verify(crypto):
    """Test signing and verification."""
    # Generate key
    gen_result = crypto.generate_key(2048)
    key_id = gen_result["key_id"]

    # Sign
    data = b"important document"
    sign_result = crypto.sign(key_id, data)
    assert sign_result["status"] == "success"
    signature = sign_result["signature"]

    # Verify
    verify_result = crypto.verify(key_id, data, signature)
    assert verify_result["status"] == "success"
    assert verify_result["valid"] is True

    # Verify with wrong data
    verify_result_bad = crypto.verify(key_id, b"wrong data", signature)
    assert verify_result_bad["valid"] is False


def test_nonexistent_key(crypto):
    """Test operations with nonexistent key."""
    result = crypto.encrypt("nonexistent", b"test")
    assert result["status"] == "error"
