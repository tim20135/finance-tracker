from database import get_connection,DATABASE_NAME
import sqlite3

def get_categories(dbName=DATABASE_NAME):
    db = get_connection(dbName)
    try:
      cursor=db.execute("""
      SELECT id,name 
      FROM categories
      ORDER BY name
      """)
      categories= cursor.fetchall()
    finally:
      db.close()
    return categories

def add_category(name,dbName=DATABASE_NAME):
     if len(name.strip())==0:
        raise ValueError("Name is empty.")
     
     db=get_connection(dbName)

     try:
          #checks if category doesn't already exist
          cursor=db.execute("""
          INSERT OR IGNORE INTO categories (name)
          VALUES (?)
          """,(name,))
          db.commit()
     except sqlite3.Error:
        db.rollback()
        raise
     finally:
        db.close()

     #returns True if insertion was successful
     return cursor.rowcount==1