"""SHA-256 hash calculator and integrity checker."""
import hashlib

EXPLANATION = """
--- EXPLANATION ---
SHA-256 creates a unique 'fingerprint' of a file.
Security goal: INTEGRITY (detects if a file was changed).
It is one-way and does NOT provide confidentiality."""


def file_hash(path):
    digest = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(4096), b""):
            digest.update(chunk)
    return digest.hexdigest()


def save_hash():
    path = input("Enter file path: ").strip()
    value = file_hash(path)
    with open(path + ".sha256", "w") as f:
        f.write(value)
    print(f"SHA-256: {value}\nHash saved to {path}.sha256")


def check_integrity():
    path = input("Enter file path: ").strip()
    with open(path + ".sha256") as f:
        saved = f.read().strip()
    current = file_hash(path)
    print(f"Saved hash  : {saved}\nCurrent hash: {current}")
    if saved == current:
        print("RESULT: OK - file is unchanged.")
    else:
        print("RESULT: WARNING - file has been CHANGED!")


def hash_menu():
    actions = {"1": save_hash, "2": check_integrity}
    while True:
        print("\n=== SHA-256 HASH & INTEGRITY ===")
        print("1. Calculate and save hash of a file\n2. Check file integrity\n0. Back")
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
    hash_menu()
