# Secure-Vault: Production-Grade Password Manager

Secure-Vault is a high-security, Zero-Knowledge password management system built to demonstrate advanced cryptographic implementations and secure data persistence.

## 🛡️ Core Security Architecture
* **Zero-Knowledge Principle:** Sensitive data is never stored in plaintext. The system generates encryption keys locally, ensuring that the service provider has no access to raw user credentials.
* **Authenticated Encryption:** Implements **AES-256-GCM**, providing both confidentiality and integrity verification for all stored records.
* **Resilient Key Derivation:** Utilizes **PBKDF2-HMAC-SHA256** with 600,000 iterations to derive strong cryptographic keys from master passwords, mitigating GPU-based brute-force attacks.
* **Cryptographic Hashing:** Uses **Argon2id** (winner of the Password Hashing Competition) for secure master password authentication.

## 🛠️ Technical Implementation
* **Language:** Python 3
* **Database:** SQLite3 (Implemented with prepared statements to prevent SQL Injection).
* **Identity Management:** Multi-layer verification for destructive actions (Update/Delete).

## 🚀 How to Run
1. Install dependencies: `pip install argon2-cffi cryptography`
2. Run the application: `python3 main.py`
