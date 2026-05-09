import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "cafeteria.db")

def connect():
    return sqlite3.connect(DB_PATH)

def create_table():
    conn = connect()
    cur = conn.cursor()
    cur.execute("""
    CREATE TABLE IF NOT EXISTS orders (
        id INTEGER PRIMARY KEY,
        item TEXT,
        quantity INTEGER,
        total INTEGER,
        date TEXT
    )
    """)
    conn.commit()
    conn.close()
