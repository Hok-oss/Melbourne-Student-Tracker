import sqlite3
import os
import hashlib
import secrets
import hmac
# DataBase Location
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATABASE_PATH = os.path.join(BASE_DIR, "database", "tracker.db")
def connect_db():
    """Connect to the SQLite database"""
    con = sqlite3.connect(DATABASE_PATH)
    con.execute("PRAGMA foreign_keys = ON")
    return con
def create_tables():
    """Create all application database tables."""
    # Create a database folder if it doesn't exist
    os.makedirs(os.path.dirname(DATABASE_PATH), exist_ok=True)
    con = connect_db()
    cur = con.cursor()
    cur.execute(""" Create table if not exists users(
                   user_id          Integer primary key autoincrement,
                   username         Text Not NULL,
                   email            Text unique not NULL,
                   password_hash    Text not NULL)""")
    cur.execute("""
        INSERT OR IGNORE INTO users
        (user_id, username, email, password_hash)
        VALUES (1, 'Demo Student','demo@example.com', 'DEVELOPMENT_ONLY')""")
    cur.execute(""" Create table if not exists transactions(
                   transaction_id   Integer primary key autoincrement,
                   user_id          Integer not Null,
                   amount           Real not Null,
                   category         Text not Null,
                   transaction_type Text not Null,
                   description      Text,
                   date             Text not Null,
                   FOREIGN KEY (user_id) REFERENCES users(user_id))""")
    # Myki tables tracking
    cur.execute(""" Create table if not exists myki_cards(
                   myki_id          Integer primary key autoincrement,
                   user_id          Integer not Null,
                   card_name        Text not Null,
                   current_balance  Real not Null default 0,
                   FOREIGN KEY (user_id) REFERENCES users(user_id))""")
    # Myki history
    cur.execute(""" Create table if not exists myki_history(
                   history_id       Integer primary key autoincrement,
                   myki_id          Integer not Null,
                   card_name        Text not Null,
                   amount           Real not Null,
                   activity_type    Text not Null,
                   date             Text not Null,
                   FOREIGN KEY (myki_id) REFERENCES myki_cards(myki_id))""")
    # Budget
    cur.execute(""" Create table if not exists budgets(
                   budget_id        Integer primary key autoincrement,
                   user_id          Integer not null,
                   category         Text not Null,
                   budget_amount    Real not Null,
                   period           Text not Null,
                   FOREIGN KEY (user_id) REFERENCES users(user_id))""") 
    con.commit()
    con.close() 
def hash_password(password):
    salt = secrets.token_bytes(16)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 600000)
    return f"{salt.hex()}:{digest.hex()}"
def verify_password(password, stored_hash):
    try:
        salt_hex, hash_hex = stored_hash.split(":")
        salt = bytes.fromhex(salt_hex)
        expected = bytes.fromhex(hash_hex)
        check = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 600000)
        return hmac.compare_digest(check, expected)
    except (ValueError, TypeError):
        return False
def register_user(username, email, password):
    username = username.strip()
    email = email.strip().lower()
    if not username or not email or not password:
        return False, "Please complete all fields."
    conn = connect_db()
    cur = conn.cursor()
    try:
        cur.execute("SELECT user_id FROM users WHERE email = ?", (email,))
        if cur.fetchone():
            return False, "Email already registered. Please sign in."
        pw_hash = hash_password(password)
        cur.execute("INSERT INTO users (username, email, password_hash) VALUES(?, ?, ?)", (username, email, pw_hash),)
        conn.commit()
        return True, "Registration successful!"
    except sqlite3.IntegrityError:
        conn.rollback()
        return False, "This email is already registered."
    except sqlite3.Error as err:
        conn.rollback()
        return False, f"Database error: {err}"
    finally:
        conn.close()
def login_user(email, password):
    email = email.strip().lower()
    if not email or not password:
        return False, "Invalid email or password.", None
    conn = connect_db()
    cur = conn.cursor()
    try:
        cur.execute("SELECT user_id, username, password_hash FROM users WHERE email = ?", (email,),)
        row = cur.fetchone()
        if not row:
            return False, "Invalid email or password.", None
        user_id, username , stored_hash = row
        if verify_password(password, stored_hash):
            return True, f"Welcome, {username}!", user_id
        return False, f"Invalid email or password.", None
    except sqlite3.Error as err:
        return False, f"Database error: {err}", None
    finally:
        conn.close()
if __name__ == "__main__":
    import tempfile
    original_path = DATABASE_PATH
    with tempfile.NamedTemporaryFile(suffix=".db") as tmp_db:
        DATABASE_PATH = tmp_db.name
        try:
            create_tables()
            print("Database setup complete.")
            conn = connect_db()
            cur = conn.cursor()
            cur.execute("SELECT name FROM sqlite_master WHERE type = 'table';")
            tables = cur.fetchall()
            for table in tables:
                print("Created table", table[0])
            conn.close()
            print("\nTesting registration...")
            success, message = register_user("Test Student", "test@example.com", "Hello12345")
            print(message)
            print("\nTesting login...")
            success, message, user_id = login_user("test@example.com", "Hello12345")
            print(message)
            print("User ID:", user_id)
        finally:
            DATABASE_PATH = original_path