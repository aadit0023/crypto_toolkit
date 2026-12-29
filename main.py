"""Cryptography Toolkit: main menu."""
from aes_module import aes_menu
from classical import classical_menu
from explain import explain_menu
from hash_module import hash_menu
from rsa_module import rsa_menu
from signature_module import signature_menu

OPTIONS = {
    "1": ("Encrypt / Decrypt a file (AES)", aes_menu),
    "2": ("Hash and integrity check (SHA-256)", hash_menu),
    "3": ("RSA keys and message encryption", rsa_menu),
    "4": ("Digital signature (sign / verify)", signature_menu),
    "5": ("Classical ciphers (Caesar / Vigenere)", classical_menu),
    "6": ("Explanation panel", explain_menu),
}


def main():
    while True:
        print("\n" + "=" * 34 + "\n   CRYPTOGRAPHY TOOLKIT\n" + "=" * 34)
        for key, (label, _) in OPTIONS.items():
            print(f"{key}. {label}")
        print("0. Exit")
        choice = input("Choose: ").strip()
        if choice == "0":
            print("Goodbye!")
            break
        if choice in OPTIONS:
            OPTIONS[choice][1]()
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nGoodbye!")
