"""RSA-2048 key generation and short-message encryption (OAEP)."""
import base64
import os
from getpass import getpass

from Crypto.Cipher import PKCS1_OAEP
from Crypto.Hash import SHA256
from Crypto.PublicKey import RSA

PUBLIC_KEY = "keys/public.pem"
PRIVATE_KEY = "keys/private.pem"
MAX_MESSAGE = 190
EXPLANATION = """
--- EXPLANATION ---
RSA is ASYMMETRIC: the public key locks, the private key unlocks.
Security goal: CONFIDENTIALITY.
RSA only handles short data, so big files use AES."""


def load_public_key():
    with open(PUBLIC_KEY, "rb") as f:
        return RSA.import_key(f.read())


def load_private_key():
    """Ask for the passphrase. Raises ValueError if it is wrong."""
    with open(PRIVATE_KEY, "rb") as f:
        data = f.read()
    return RSA.import_key(data, passphrase=getpass("Enter private key passphrase: "))


def generate_keys():
    if os.path.exists(PRIVATE_KEY):
        if input("Keys already exist. Overwrite them? (y/n): ").strip().lower() != "y":
            return
    passphrase = getpass("Choose a passphrase to protect the private key: ")
    if not passphrase:
        print("FAILED: passphrase cannot be empty.")
        return
    print("Generating keys... please wait.")
    key = RSA.generate(2048)
    os.makedirs("keys", exist_ok=True)
    with open(PRIVATE_KEY, "wb") as f:
        f.write(key.export_key(passphrase=passphrase, pkcs=8,
                               protection="PBKDF2WithHMAC-SHA1AndAES256-CBC"))
    with open(PUBLIC_KEY, "wb") as f:
        f.write(key.publickey().export_key())
    print(f"Keys saved: {PUBLIC_KEY} and {PRIVATE_KEY}")


def encrypt_message():
    message = input("Enter a short message: ").encode()
    if len(message) > MAX_MESSAGE:
        print(f"FAILED: message is longer than {MAX_MESSAGE} bytes.")
        return
    cipher = PKCS1_OAEP.new(load_public_key(), hashAlgo=SHA256)
    encrypted = base64.b64encode(cipher.encrypt(message)).decode()
    with open("encrypted_message.txt", "w") as f:
        f.write(encrypted)
    print(f"Encrypted (base64):\n{encrypted}\nSaved to encrypted_message.txt")


def decrypt_message():
    with open("encrypted_message.txt") as f:
        data = base64.b64decode(f.read())
    try:
        cipher = PKCS1_OAEP.new(load_private_key(), hashAlgo=SHA256)
        print("Decrypted message:", cipher.decrypt(data).decode())
    except ValueError:
        print("FAILED: wrong passphrase or damaged message.")


def show_public_key():
    with open(PUBLIC_KEY) as f:
        print(f.read())


def rsa_menu():
    actions = {"1": generate_keys, "2": encrypt_message,
               "3": decrypt_message, "4": show_public_key}
    while True:
        print("\n=== RSA KEYS & MESSAGE ENCRYPTION ===")
        print("1. Generate RSA key pair\n2. Encrypt a message (public key)\n"
              "3. Decrypt a message (private key)\n4. Show public key\n0. Back")
        choice = input("Choose: ").strip()
        if choice == "0":
            return
        if choice not in actions:
            print("Invalid choice.")
            continue
        try:
            actions[choice]()
            print(EXPLANATION)
        except FileNotFoundError:
            print("FAILED: file not found. Generate keys / encrypt a message first.")


if __name__ == "__main__":
    rsa_menu()
