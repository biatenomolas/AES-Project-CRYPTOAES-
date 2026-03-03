# tests.py - Tests unitaires AES-128 (ECB + CBC)

import unittest
import os
from aes import AES

def pad(data: bytes) -> bytes:
    """PKCS7 padding"""
    padding_len = 16 - (len(data) % 16)
    return data + bytes([padding_len] * padding_len)

def unpad(data: bytes) -> bytes:
    """Remove PKCS7 padding"""
    padding_len = data[-1]
    if padding_len == 0 or padding_len > 16:
        raise ValueError("Invalid padding")
    return data[:-padding_len]

class TestAES(unittest.TestCase):
    def setUp(self):
        self.key = bytes.fromhex("000102030405060708090a0b0c0d0e0f")
        self.aes = AES(self.key)
        self.plaintext = bytes.fromhex("00112233445566778899aabbccddeeff")
        self.ciphertext_ecb = bytes.fromhex("69c4e0d86a7b0430d8cdb78070b4c55a")

    def test_encrypt_ecb(self):
        result = self.aes.encrypt_block(self.plaintext)
        self.assertEqual(result, self.ciphertext_ecb)

    def test_decrypt_ecb(self):
        result = self.aes.decrypt_block(self.ciphertext_ecb)
        self.assertEqual(result, self.plaintext)

    def test_cbc_round_trip(self):
        """Test complet aller-retour en mode CBC"""
        plaintext = b"Test CBC pour projet ecole AES-128"
        key = os.urandom(16)
        aes = AES(key)

        # Chiffrement CBC
        iv = os.urandom(16)
        ciphertext = iv
        previous = iv
        padded = pad(plaintext)

        for i in range(0, len(padded), 16):
            block = padded[i:i+16]
            block = bytes(a ^ b for a, b in zip(block, previous))
            encrypted = aes.encrypt_block(block)
            ciphertext += encrypted
            previous = encrypted

        # Déchiffrement CBC
        iv = ciphertext[:16]
        ct = ciphertext[16:]
        decrypted = b''
        previous = iv

        for i in range(0, len(ct), 16):
            block = ct[i:i+16]
            dec_block = aes.decrypt_block(block)
            plain_block = bytes(a ^ b for a, b in zip(dec_block, previous))
            decrypted += plain_block
            previous = block

        result = unpad(decrypted)
        self.assertEqual(result, plaintext)

if __name__ == "__main__":
    unittest.main(verbosity=2)