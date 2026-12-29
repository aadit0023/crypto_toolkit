"""Password-based AES-256-GCM file encryption."""
from getpass import getpass

from Crypto.Cipher import AES
from Crypto.Hash import SHA256
from Crypto.Protocol.KDF import PBKDF2
from Crypto.Random import get_random_bytes

ITERATIONS = 200_000
EXPLANATION = """
--- EXPLANATION ---
AES is a SYMMETRIC cipher: one secret key locks and unlocks.
Your password is turned into a key using PBKDF2 and a random salt.
AES-GCM adds a tag, so changes to the file are detected.
Security goals: CONFIDENTIALITY and INTEGRITY."""


def derive_key(password, salt):
    return PBKDF2(password, salt, dkLen=32, count=ITERATIONS, hmac_hash_module=SHA256)


def encrypt_file():
    path = input("Enter file path: ").strip()
    with open(path, "rb") as f:
        data = f.read()
    password = getpass("Enter password: ")
    if not password:
        print("FAILED: password cannot be empty.")
        return
    salt, nonce = get_random_bytes(16), get_random_bytes(16)
    cipher = AES.new(derive_key(password, salt), AES.MODE_GCM, nonce=nonce)
    ciphertext, tag = cipher.encrypt_and_digest(data)
    with open(path + ".enc", "wb") as f:
        f.write(salt + nonce + tag + ciphertext)
    print(f"Encrypted file saved as: {path}.enc")


def decrypt_file():
    path = input("Enter encrypted file path (.enc): ").strip()
    with open(path, "rb") as f:
        blob = f.read()
    salt, nonce, tag, ciphertext = blob[:16], blob[16:32], blob[32:48], blob[48:]
    password = getpass("Enter password: ")
    try:
        cipher = AES.new(derive_key(password, salt), AES.MODE_GCM, nonce=nonce)
        data = cipher.decrypt_and_verify(ciphertext, tag)
    except ValueError:
        print("FAILED: wrong password or the file was changed.")
        return
    output = path.removesuffix(".enc") + ".dec"
    with open(output, "wb") as f:
        f.write(data)
    print(f"Decrypted file saved as: {output}")


def aes_menu():
    actions = {"1": encrypt_file, "2": decrypt_file}
    while True:
        print("\n=== AES FILE ENCRYPTION ===\n1. Encrypt a file\n2. Decrypt a file\n0. Back")
        choice = input("Choose: ").strip()
        if choice == "0":
            return
        if choice not in actions:
            print("Invalid choice.")
            continue
        try:
            actions[choice]()
            print(EXPLANATION)
        except OSError as error:
            print(f"FAILED: {error}")


if __name__ == "__main__":
    aes_menu()
