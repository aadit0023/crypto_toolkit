"""Digital signatures with RSA-PSS and SHA-256."""
from Crypto.Hash import SHA256
from Crypto.Signature import pss

from rsa_module import load_private_key, load_public_key

EXPLANATION = """
--- EXPLANATION ---
A signature is made with the PRIVATE key and checked with the PUBLIC key.
Security goals: INTEGRITY, AUTHENTICATION, NON-REPUDIATION.
It does NOT hide the file (no confidentiality)."""


def read_file(path):
    with open(path, "rb") as f:
        return f.read()


def is_valid(data, signature):
    try:
        pss.new(load_public_key()).verify(SHA256.new(data), signature)
        return True
    except ValueError:
        return False


def sign_file():
    path = input("Enter file path to sign: ").strip()
    data = read_file(path)
    try:
        key = load_private_key()
    except ValueError:
        print("FAILED: wrong passphrase.")
        return
    with open(path + ".sig", "wb") as f:
        f.write(pss.new(key).sign(SHA256.new(data)))
    print(f"File signed. Signature saved as: {path}.sig")


def verify_file():
    path = input("Enter file path to verify: ").strip()
    if is_valid(read_file(path), read_file(path + ".sig")):
        print("RESULT: VALID - file is authentic and unchanged.")
    else:
        print("RESULT: INVALID - file was changed or signature is wrong!")


def one_byte_demo():
    path = input("Enter a SIGNED file path: ").strip()
    data = read_file(path)
    signature = read_file(path + ".sig")
    if not data:
        print("FAILED: the file is empty.")
        return
    tampered = bytes([data[0] ^ 1]) + data[1:]
    print(f"Original hash: {SHA256.new(data).hexdigest()}")
    print(f"Tampered hash: {SHA256.new(tampered).hexdigest()}")
    print("Original ->", "VALID" if is_valid(data, signature) else "INVALID")
    print("Tampered ->", "VALID" if is_valid(tampered, signature) else "INVALID")


def signature_menu():
    actions = {"1": sign_file, "2": verify_file, "3": one_byte_demo}
    while True:
        print("\n=== DIGITAL SIGNATURE ===")
        print("1. Sign a file (private key)\n2. Verify a file (public key)\n"
              "3. One-byte change demo\n0. Back")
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
    signature_menu()
