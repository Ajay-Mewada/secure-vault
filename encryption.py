import os
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

# 1. The Key Derivation Function (KDF)
def derive_key(master_password: str, salt: bytes):
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=600000,
    )
    return kdf.derive(master_password.encode())

# 2. The Encryption Function
def encrypt_password(key, plaintext_password):
    aesgcm = AESGCM(key)
    nonce = os.urandom(12) 
    ciphertext = aesgcm.encrypt(nonce, plaintext_password.encode(), None)
    return nonce + ciphertext

# 3. The Decryption Function
def decrypt_password(key, encrypted_data):
    nonce = encrypted_data[:12]
    ciphertext = encrypted_data[12:]
    aesgcm = AESGCM(key)
    decrypted = aesgcm.decrypt(nonce, ciphertext, None)
    return decrypted.decode()

# --- Testing the Logic ---
#master_pass = "my_master_password"
#salt = os.urandom(16) 

## No 'import' needed here anymore!
#key = derive_key(master_pass, salt)

#secret_to_hide = "MyGmailPassword123"
#encrypted_blob = encrypt_password(key, secret_to_hide)
#print(f"Locked Vault Data (Encrypted): {encrypted_blob.hex()}")

#decrypted_secret = decrypt_password(key, encrypted_blob)
#print(f"Unlocked Secret: {decrypted_secret}")
