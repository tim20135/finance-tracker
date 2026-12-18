import sqlite3

DATABASE_NAME = "finance.db"

def get_connection(dbName=DATABASE_NAME):
    connection = sqlite3.connect(dbName)
    connection.execute("PRAGMA foreign_keys = ON")
    return connection

def initialise_db(dbName=DATABASE_NAME):
    db =get_connection(dbName)

    try:
        db.execute("""
        CREATE TABLE IF NOT EXISTS categories (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL UNIQUE
        )
        """)

        db.execute("""
        CREATE TABLE IF NOT EXISTS transactions (
        id INTEGER PRIMARY KEY,
        amount INTEGER NOT NULL CHECK (amount > 0),
        type TEXT NOT NULL CHECK (type IN ('income', 'expense')),
        category_id INTEGER,
        description TEXT,
        transaction_date TEXT NOT NULL,
        FOREIGN KEY (category_id) REFERENCES categories(id)
        )
        """)
        db.commit()
    except sqlite3.Error:
        db.rollback()
        raise
    finally:
        db.close()