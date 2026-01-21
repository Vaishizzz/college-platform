import sqlite3
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime

DB_NAME = "college.db"


# -------------------------------
# DB CONNECTION
# -------------------------------
def get_db():
    return sqlite3.connect(DB_NAME, check_same_thread=False)


# -------------------------------
# INIT DB
# -------------------------------
def init_db():
    conn = get_db()
    cur = conn.cursor()

    # USERS
    cur.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL,
        role TEXT NOT NULL,
        department TEXT NOT NULL
    )
    """)

    # COMMUNITY POSTS
    cur.execute("""
    CREATE TABLE IF NOT EXISTS posts (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT,
        role TEXT,
        message TEXT,
        created_at TEXT
    )
    """)

    # ADMIN LOGS
    cur.execute("""
    CREATE TABLE IF NOT EXISTS admin_logs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT,
        role TEXT,
        department TEXT,
        action TEXT,
        timestamp TEXT
    )
    """)

    conn.commit()
    conn.close()


# -------------------------------
# USERS
# -------------------------------
def add_user(username, password, role, department):
    try:
        conn = get_db()
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO users VALUES (NULL, ?, ?, ?, ?)",
            (username, generate_password_hash(password), role, department)
        )
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        return False
    finally:
        conn.close()


def authenticate_user(username, password):
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT * FROM users WHERE username=?", (username,))
    row = cur.fetchone()
    conn.close()

    if row and check_password_hash(row[2], password):
        return {
            "id": row[0],
            "username": row[1],
            "role": row[3],
            "department": row[4]
        }
    return None


def get_user_by_username(username):
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT * FROM users WHERE username=?", (username,))
    row = cur.fetchone()
    conn.close()

    if row:
        return {
            "id": row[0],
            "username": row[1],
            "role": row[3],
            "department": row[4]
        }
    return None


def update_password(username, new_password):
    conn = get_db()
    cur = conn.cursor()
    cur.execute(
        "UPDATE users SET password=? WHERE username=?",
        (generate_password_hash(new_password), username)
    )
    conn.commit()
    conn.close()


# -------------------------------
# COMMUNITY
# -------------------------------
def add_post(username, role, message):
    conn = get_db()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO posts VALUES (NULL, ?, ?, ?, ?)",
        (username, role, message, datetime.now().strftime("%Y-%m-%d %H:%M"))
    )
    conn.commit()
    conn.close()


def get_posts():
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT * FROM posts ORDER BY id DESC")
    rows = cur.fetchall()
    conn.close()
    return rows


# -------------------------------
# ADMIN LOGS
# -------------------------------
def add_admin_log(username, role, department, action):
    conn = get_db()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO admin_logs VALUES (NULL, ?, ?, ?, ?, ?)",
        (
            username,
            role,
            department,
            action,
            datetime.now().strftime("%Y-%m-%d %H:%M")
        )
    )
    conn.commit()
    conn.close()


def get_admin_logs():
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT * FROM admin_logs ORDER BY id DESC")
    rows = cur.fetchall()
    conn.close()
    return rows
