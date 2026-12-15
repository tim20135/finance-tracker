from database import get_connection
import sqlite3

def get_categories():
    db = get_connection()
    cursor=db.execute("""
    SELECT id,name 
    FROM categories
    ORDER BY name
    """)
    categories= cursor.fetchall()
    db.close()
    return categories

def add_category(name):
     db=get_connection()

     try:
          db.execute("""
          INSERT OR IGNORE INTO categories (name)
          VALUES (?)
          """,(name,))
          db.commit()
     except sqlite3.Error:
        db.rollback()
        raise
     finally:
        db.close()