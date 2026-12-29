# Cryptography Toolkit: Encryption, Hashing and Digital Signatures

A menu-driven Python tool to protect and verify files and messages.
Group project for Essentials of Cyber Security, DIT University.

## Features
- AES-256-GCM file encryption with a PBKDF2 password-derived key
- SHA-256 hash calculator and integrity checker
- RSA-2048 key generation and message encryption (OAEP)
- Digital signatures (RSA-PSS) with a one-byte-change demo
- Caesar and Vigenere ciphers with a brute-force demo
- Explanation panel mapping features to security goals

## Run
```bash
python3 -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

## Team
Kriti Kumari Khetan, Jaskirat Chawla, Arjun Chaudhary, Aditya Yadav

## Limitations
Command-line only, short RSA messages, no certificates. For learning use.
