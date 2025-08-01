import sqlite3

DB_NAME = "books.db"

def get_db_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with sqlite3.connect(DB_NAME) as conn:
        with open("schema.sql") as f:
            conn.executescript(f.read())
