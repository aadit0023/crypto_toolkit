"""Explanation panel: features and the security goals they provide."""
GOALS = ("Confidentiality", "Integrity", "Authentication", "Non-repudiation")

FEATURES = {
    "1": ("AES file encryption", "Locks a file with a password-derived key (PBKDF2 + AES-256-GCM).",
          (True, True, False, False)),
    "2": ("SHA-256 integrity checker", "Fingerprints a file and detects changes.",
          (False, True, False, False)),
    "3": ("RSA message encryption", "Public key locks a short message, private key unlocks it.",
          (True, False, False, False)),
    "4": ("Digital signature", "Private key signs a file's hash, public key verifies it.",
          (False, True, True, True)),
    "5": ("Classical ciphers", "Old letter-shifting methods, easily broken.",
          (False, False, False, False)),
}

COMPARISON = """
ENCODING   (Base64): changes format only. Anyone can reverse it.
HASHING    (SHA-256): one-way fingerprint, used for integrity.
ENCRYPTION (AES, RSA): hides data; reversible only with the right key."""


def summary_table():
    print(f"\n{'Feature':28}{'Conf.':7}{'Integ.':8}{'Auth.':7}Non-rep.")
    for name, _, flags in FEATURES.values():
        a, b, c, d = ("YES" if flag else "-" for flag in flags)
        print(f"{name:28}{a:7}{b:8}{c:7}{d}")


def explain_menu():
    while True:
        print("\n=== EXPLANATION PANEL ===")
        for key, (name, _, _) in FEATURES.items():
            print(f"{key}. {name}")
        print("6. Summary table\n7. Encoding vs hashing vs encryption\n0. Back")
        choice = input("Choose: ").strip()
        if choice == "0":
            return
        if choice in FEATURES:
            name, text, flags = FEATURES[choice]
            print(f"\n{name}\nWhat it does: {text}\nSecurity goals:")
            for goal, flag in zip(GOALS, flags):
                print(f"  [{'YES' if flag else 'no '}] {goal}")
        elif choice == "6":
            summary_table()
        elif choice == "7":
            print(COMPARISON)
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    explain_menu()
