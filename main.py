import sqlite3
import hashlib
import secrets
import re
import hmac

conn = sqlite3.connect("users.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    salt TEXT NOT NULL,
    password_hash TEXT NOT NULL
)
""")
conn.commit()


def hash_password(password, salt):
    return hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        bytes.fromhex(salt),
        600000
    ).hex()


def validate_password(password):
    if len(password) < 8:
        return False

    if not re.search(r"[A-Z]", password):
        return False

    if not re.search(r"[a-z]", password):
        return False

    if not re.search(r"[0-9]", password):
        return False

    if not re.search(r"[^A-Za-z0-9]", password):
        return False

    return True


def register():
    print("\n--- Secure Registration ---")

    username = input("Enter username: ").strip()
    password = input("Enter password: ")

    if len(username) < 3:
        print("Username must contain at least 3 characters.")
        return

    if not validate_password(password):
        print("Password must contain 8 characters, uppercase, lowercase, number and special character.")
        return

    salt = secrets.token_hex(16)
    password_hash = hash_password(password, salt)

    try:
        cursor.execute(
            "INSERT INTO users (username, salt, password_hash) VALUES (?, ?, ?)",
            (username, salt, password_hash)
        )
        conn.commit()
        print("Secure registration successful!")

    except sqlite3.IntegrityError:
        print("Username already exists.")


def login():
    print("\n--- Secure Login ---")

    username = input("Enter username: ").strip()
    password = input("Enter password: ")

    cursor.execute(
        "SELECT salt, password_hash FROM users WHERE username = ?",
        (username,)
    )

    user = cursor.fetchone()

    if user:
        salt, stored_hash = user
        entered_hash = hash_password(password, salt)

        if hmac.compare_digest(entered_hash, stored_hash):
            print("Login successful! Welcome", username)
            return

    print("Invalid username or password.")


while True:
    print("\n===== SECURE LOGIN SYSTEM =====")
    print("1. Register")
    print("2. Login")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        register()
    elif choice == "2":
        login()
    elif choice == "3":
        print("Thank you!")
        break
    else:
        print("Invalid choice.")

conn.close()