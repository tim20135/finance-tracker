from database import DATABASE_NAME
from database import get_connection

def get_total_income(dbName=DATABASE_NAME):
    db=get_connection(dbName)
    try:
        cursor=db.execute("""
        SELECT SUM(amount)
        FROM transactions
        WHERE type="income"
        """)
        total =cursor.fetchone()[0]

        if total==None:
            total=0

        return total
    finally:
        db.close()

def get_total_expenses(dbName=DATABASE_NAME):
    db=get_connection(dbName)
    try:
        cursor=db.execute("""
        SELECT SUM(amount)
        FROM transactions
        WHERE type="expense"
        """)
        total =cursor.fetchone()[0]

        if total==None:
            total=0
            
        return total
    finally:
        db.close()

def get_balance(dbName=DATABASE_NAME):
    return get_total_income(dbName)-get_total_expenses(dbName)