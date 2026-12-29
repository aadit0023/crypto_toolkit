"""Caesar and Vigenere ciphers (learning demo only, NOT secure)."""
import string

WHY_INSECURE = """
Caesar has only 25 keys, so brute force breaks it instantly.
Vigenere repeats its keyword, so frequency analysis can find the key.
Modern systems use AES, which has 2^256 possible keys."""


def shift_char(char, shift):
    for alphabet in (string.ascii_lowercase, string.ascii_uppercase):
        if char in alphabet:
            return alphabet[(alphabet.index(char) + shift) % 26]
    return char


def caesar(text, shift):
    return "".join(shift_char(c, shift) for c in text)


def vigenere(text, keyword, decrypt=False):
    shifts = [string.ascii_lowercase.index(k) for k in keyword.lower()]
    result, position = [], 0
    for char in text:
        if char in string.ascii_letters:
            shift = shifts[position % len(shifts)]
            result.append(shift_char(char, -shift if decrypt else shift))
            position += 1
        else:
            result.append(char)
    return "".join(result)


def run_caesar(decrypt):
    text = input("Enter text: ")
    try:
        shift = int(input("Enter shift (number 1-25): "))
    except ValueError:
        print("FAILED: shift must be a number.")
        return
    print("Result:", caesar(text, -shift if decrypt else shift))


def run_vigenere(decrypt):
    text = input("Enter text: ")
    keyword = input("Enter keyword (letters only): ").strip()
    if not (keyword.isascii() and keyword.isalpha()):
        print("FAILED: keyword must contain letters only.")
        return
    print("Result:", vigenere(text, keyword, decrypt))


def brute_force():
    text = input("Enter Caesar-encrypted text: ")
    for shift in range(1, 26):
        print(f"Shift {shift:2}: {caesar(text, -shift)}")


def classical_menu():
    actions = {
        "1": lambda: run_caesar(False), "2": lambda: run_caesar(True),
        "3": lambda: run_vigenere(False), "4": lambda: run_vigenere(True),
        "5": brute_force, "6": lambda: print(WHY_INSECURE),
    }
    while True:
        print("\n=== CLASSICAL CIPHERS ===\n1. Caesar encrypt\n2. Caesar decrypt\n"
              "3. Vigenere encrypt\n4. Vigenere decrypt\n"
              "5. Break a Caesar cipher (brute force demo)\n"
              "6. Why are these ciphers insecure?\n0. Back")
        choice = input("Choose: ").strip()
        if choice == "0":
            return
        if choice in actions:
            actions[choice]()
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    classical_menu()
