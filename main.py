# main.py - Interface ligne de commande AES-128 avec support CBC (recommandé)

import argparse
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

def encrypt(data: bytes, key: bytes, mode: str = "cbc") -> bytes:
    """Encrypt with AES-128 (ECB or CBC)"""
    data = pad(data)
    aes = AES(key)

    if mode == "ecb":
        ciphertext = b''
        for i in range(0, len(data), 16):
            ciphertext += aes.encrypt_block(data[i:i+16])
        return ciphertext

    # Mode CBC (par défaut)
    iv = os.urandom(16)                     # IV aléatoire sécurisé
    ciphertext = iv                         # On stocke l'IV au début
    previous = iv

    for i in range(0, len(data), 16):
        block = data[i:i+16]
        block = bytes(a ^ b for a, b in zip(block, previous))
        encrypted = aes.encrypt_block(block)
        ciphertext += encrypted
        previous = encrypted

    return ciphertext

def decrypt(data: bytes, key: bytes, mode: str = "cbc") -> bytes:
    """Decrypt with AES-128 (ECB or CBC)"""
    aes = AES(key)

    if mode == "ecb":
        plaintext = b''
        for i in range(0, len(data), 16):
            plaintext += aes.decrypt_block(data[i:i+16])
        return unpad(plaintext)

    # Mode CBC
    iv = data[:16]
    ciphertext = data[16:]
    plaintext = b''
    previous = iv

    for i in range(0, len(ciphertext), 16):
        block = ciphertext[i:i+16]
        decrypted = aes.decrypt_block(block)
        plain_block = bytes(a ^ b for a, b in zip(decrypted, previous))
        plaintext += plain_block
        previous = block

    return unpad(plaintext)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="AES-128 Encryption Tool - CBC par défaut")
    parser.add_argument("mode", choices=["encrypt", "decrypt"], help="Opération")
    parser.add_argument("--text", type=str, help="Texte à traiter")
    parser.add_argument("--file", type=str, help="Fichier à traiter")
    parser.add_argument("--output", type=str, default="result", help="Nom du fichier de sortie")
    parser.add_argument("--ecb", action="store_true", help="Utiliser le mode ECB au lieu de CBC")
    parser.add_argument("key", type=str, help="Clé 128 bits en hexadécimal (32 caractères)")

    args = parser.parse_args()
    key_bytes = bytes.fromhex(args.key)

    if len(key_bytes) != 16:
        print("Erreur : La clé doit faire exactement 32 caractères hexadécimaux")
        exit(1)

    op_mode = "ecb" if args.ecb else "cbc"

    if args.text:
        if args.mode == "encrypt":
            result = encrypt(args.text.encode("utf-8"), key_bytes, op_mode)
            print("Ciphertext (hex):", result.hex())
        else:
            result = decrypt(bytes.fromhex(args.text), key_bytes, op_mode)
            print("Plaintext:", result.decode("utf-8"))

    elif args.file:
        with open(args.file, "rb") as f:
            data = f.read()
        if args.mode == "encrypt":
            result = encrypt(data, key_bytes, op_mode)
            output_file = f"{args.output}.enc"
        else:
            result = decrypt(data, key_bytes, op_mode)
            output_file = f"{args.output}.dec"
        with open(output_file, "wb") as f:
            f.write(result)
        print(f"Fichier sauvegardé : {output_file}")
    else:
        print("Erreur : Utilisez --text ou --file")