import hashlib
from backend.db import get_connection

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def create_admin(username, password):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO admins (username, password_hash) VALUES (?, ?)",
        (username, hash_password(password))
    )
    conn.commit()
    conn.close()

def verify_admin(username, password):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "SELECT password_hash FROM admins WHERE username = ?", (username,)
    )
    row = cur.fetchone()
    conn.close()
    return row and row["password_hash"] == hash_password(password)
