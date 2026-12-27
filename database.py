import sqlite3

def get_connected():
    conn = sqlite3.connect("finance.db")
    conn.row_factory = sqlite3.Row
    return conn

def create_tables():
    conn = get_connected()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS needs_transection\
    (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    price INTEGER NOT NULL CHECK ( price > 0),
    month INTEGER NOT NULL CHECK(month BETWEEN 1 AND 12),
    year INTEGER NOT NULL
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS wants_transection
    (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    price INTEGER NOT NULL CHECK ( price > 0),
    month INTEGER NOT NULL CHECK(month BETWEEN 1 AND 12),
    year INTEGER NOT NULL,
    why TEXT NOT NULL
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS monthly_budget (
    year INTEGER NOT NULL,
    month INTEGER NOT NULL CHECK (month BETWEEN 1 AND 12),
    income INTEGER NOT NULL CHECK (income >= 0),
    wants_limit INTEGER NOT NULL CHECK (wants_limit >= 0),
    PRIMARY KEY (year, month)
    )
    """)

    conn.commit()
    conn.close()

create_tables()

