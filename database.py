import sqlite3

def initialize_db():
    conn = sqlite3.connect('vault.db')
    cursor = conn.cursor()
    # Table for user credentials
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS secrets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            service TEXT NOT NULL,
            salt BLOB NOT NULL,
            encrypted_data BLOB NOT NULL
        )
    ''')
    # Table for the Master Password Hash
    cursor.execute('CREATE TABLE IF NOT EXISTS master (id INTEGER PRIMARY KEY, hash TEXT NOT NULL)')
    conn.commit()
    conn.close()

def get_master_hash():
    conn = sqlite3.connect('vault.db')
    cursor = conn.cursor()
    try:
        cursor.execute('SELECT hash FROM master WHERE id = 1')
        result = cursor.fetchone()
        return result[0] if result else None
    except sqlite3.OperationalError:
        return None
    finally:
        conn.close()

def set_master_hash(hash_str):
    conn = sqlite3.connect('vault.db')
    cursor = conn.cursor()
    cursor.execute('INSERT INTO master (id, hash) VALUES (1, ?)', (hash_str,))
    conn.commit()
    conn.close()

# Keep your existing save_secret, get_all_secrets, update_secret, delete_secret here...
def save_secret(service, salt, encrypted_data):
    conn = sqlite3.connect('vault.db')
    cursor = conn.cursor()
    cursor.execute('INSERT INTO secrets (service, salt, encrypted_data) VALUES (?, ?, ?)', (service, salt, encrypted_data))
    conn.commit()
    conn.close()

def get_all_secrets():
    conn = sqlite3.connect('vault.db')
    cursor = conn.cursor()
    cursor.execute('SELECT id, service, salt, encrypted_data FROM secrets')
    results = cursor.fetchall()
    conn.close()
    return results

def update_secret(entry_id, new_salt, new_encrypted_data):
    conn = sqlite3.connect('vault.db')
    cursor = conn.cursor()
    cursor.execute('UPDATE secrets SET salt = ?, encrypted_data = ? WHERE id = ?', (new_salt, new_encrypted_data, entry_id))
    conn.commit()
    conn.close()

def delete_secret(entry_id):
    conn = sqlite3.connect('vault.db')
    cursor = conn.cursor()
    cursor.execute('DELETE FROM secrets WHERE id = ?', (entry_id,))
    conn.commit()
    conn.close()
