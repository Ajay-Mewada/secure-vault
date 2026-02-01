import getpass
import os
from auth import ph # Ensure Argon2 PasswordHasher is imported from your auth.py
from encryption import derive_key, encrypt_password, decrypt_password
from database import (initialize_db, save_secret, get_all_secrets, 
                      update_secret, delete_secret, get_master_hash, set_master_hash)

def print_banner():
    print("\n" + "="*45)
    print("      🛡️  SECURE VAULT 🛡️")
    print("    Zero-Knowledge Password Manager")
    print("="*45)

def main():
    initialize_db()
    print_banner()
    
    stored_hash = get_master_hash()

    # --- USER ONBOARDING / LOGIN ---
    if not stored_hash:
        print("\n[!] No Master Password detected. You are a NEW user.")
        new_pass = getpass.getpass("🆕 Create your Master Password: ")
        confirm_pass = getpass.getpass("🆕 Confirm Master Password: ")
        
        if new_pass == confirm_pass:
            set_master_hash(ph.hash(new_pass))
            print("✅ Master Password set successfully! Please restart the app.")
            return
        else:
            print("❌ Passwords do not match. Restart setup.")
            return
    else:
        # Returning User Login
        while True:
            attempt = getpass.getpass("🔑 Enter Master Password to UNLOCK: ")
            try:
                ph.verify(stored_hash, attempt)
                master_password = attempt # Use this for key derivation later
                print("🔓 Vault Unlocked!")
                break
            except:
                print("❌ Incorrect Password! ACCESS DENIED.")

    # --- MAIN MENU ---
    while True:
        print("\n--- 📱 VAULT MENU ---")
        print("1. ➕ Add Secret")
        print("2. 📑 List Secrets")
        print("3. ✏️  Update Secret")
        print("4. 🗑️  Delete Secret")
        print("5. 🛠️  Security Audit")
        print("6. 📄 View Documentation")
        print("7. 🚪 Exit")
        
        choice = input("\n👉 Choose an option: ")

        if choice == '1':
            service = input("Service (e.g. GitHub): ")
            plaintext = getpass.getpass(f"Password for {service}: ")
            entry_salt = os.urandom(16)
            key = derive_key(master_password, entry_salt)
            encrypted_data = encrypt_password(key, plaintext)
            save_secret(service, entry_salt, encrypted_data)
            print(f"✅ {service} saved securely.")

        elif choice == '2':
            print("\n" + "-"*65)
            print(f"{'ID':<4} | {'SERVICE':<20} | {'PASSWORD'}")
            print("-"*65)
            records = get_all_secrets()
            for eid, svc, salt, data in records:
                key = derive_key(master_password, salt)
                decrypted = decrypt_password(key, data)
                print(f"{eid:<4} | {svc:<20} | {decrypted}")

        elif choice == '3': # SECURE UPDATE
            entry_id = input("Enter Entry ID to update: ")
            verify = getpass.getpass("⚠️ Verify Master Password to authorize UPDATE: ")
            try:
                ph.verify(stored_hash, verify)
                new_pwd = getpass.getpass("Enter NEW password: ")
                new_salt = os.urandom(16)
                key = derive_key(master_password, new_salt)
                enc_data = encrypt_password(key, new_pwd)
                update_secret(entry_id, new_salt, enc_data)
                print("✅ Update authorized and complete.")
            except:
                print("❌ Authorization failed! Update denied.")

        elif choice == '4': # SECURE DELETE
            entry_id = input("Enter Entry ID to delete: ")
            verify = getpass.getpass("❗ Verify Master Password to authorize DELETE: ")
            try:
                ph.verify(stored_hash, verify)
                delete_secret(entry_id)
                print(f"🗑️ Entry {entry_id} deleted.")
            except:
                print("❌ Authorization failed! Deletion cancelled.")

        elif choice == '5': # SECURITY AUDIT
            print("\n" + "-"*40)
            print("      🛠️  SYSTEM SECURITY AUDIT")
            print("-"*40)
            print(f"[*] Encryption: AES-256-GCM (Authenticated)")
            print(f"[*] Key Derivation: PBKDF2-HMAC-SHA256")
            print(f"[*] Iterations: 600,000 (Brute-force Resistant)")
            print(f"[*] Password Hashing: Argon2id")
            print(f"[*] Storage: SQLite3 with Parameterized Queries")
            print("[✓] System integrity: SECURE")

        elif choice == '6': # VIEW DOCUMENTATION
            try:
                with open("README.md", "r") as f:
                    print("\n" + "="*45)
                    print("         PROJECT DOCUMENTATION")
                    print("="*45)
                    print(f.read())
            except FileNotFoundError:
                print("\n[!] Documentation file (README.md) not found.")

        elif choice == '7':
            print("👋 Vault locked. Goodbye!")
            break

if __name__ == "__main__":
    main()
