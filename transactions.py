import sqlite3
from database import get_connection,DATABASE_NAME
from datetime import date as Date

def add_transaction(value, transaction_type, category_id, description, date,dbName=DATABASE_NAME):

    #ensures that field values are in the correct format
    #if invalid these functions will raise ValueError
    check_amount(value)
    transaction_type=check_type(transaction_type)
    check_date(date)
    if category_id!=None:
        check_category(category_id,dbName)

    db=get_connection(dbName)

    try:
        db.execute("""
        INSERT INTO transactions(
        amount,type,category_id,description,transaction_date
        )
        VALUES(?,?,?,?,?)

        """,(value, transaction_type, category_id, description, date))
        db.commit()

    #rollback any changes if insertion fails
    except sqlite3.Error:
        db.rollback()
        raise
    finally:
        db.close()

def get_transactions(dbName=DATABASE_NAME):
    db=get_connection(dbName)

    try:
        #returns fields verbatim as a tuple, except categories where id is replaced with name
        cursor=db.execute("""
        SELECT
        transactions.id,
        transactions.amount,
        transactions.type,
        categories.name,
        transactions.description,
        transactions.transaction_date
        FROM transactions
        LEFT JOIN categories
        ON transactions.category_id=categories.id
        ORDER BY transactions.id
        """)

        transactions = cursor.fetchall()

        return transactions

    except sqlite3.Error:
        raise
    finally:
        db.close()

def delete_transaction(id_num,dbName=DATABASE_NAME):
    db=get_connection(dbName)

    try:
        cursor=db.execute("""
        DELETE
        FROM transactions
        WHERE id = ?
        """,(id_num,))

        db.commit()

        #checks whether deletion was successful
        if cursor.rowcount ==1:
                return True
        else:
                return False
        
    except sqlite3.Error:
            db.rollback()
            raise
    finally:
         db.close()

def check_amount(amount):
     if type(amount)==int and amount > 0:
          return True
     else:
          raise ValueError("Amount was not integer and positive (in pence)")

def check_type(type):
     type = type.lower()
     if type!="income" and type!="expense":
          raise ValueError("Type not known")
     else:
          return type

def check_date(date):
     #checks date is in the right format using datetime library
     if not isinstance(date,str):
        raise ValueError("String expected.")
     try:
        Date.fromisoformat(date)
     except ValueError:
        raise ValueError("Date is not in YYYY-MM-DD format.")
     return True

def check_category(category,dbName=DATABASE_NAME):
    db=get_connection(dbName)
    try:
        #check if category name exists in database
        cursor=db.execute("""
        SELECT id
        FROM categories
        WHERE id = ?
        """,(category,))
        #checking if the search returns a record
        line = cursor.fetchone()
        if line!=None:
            return True
        else:
            raise ValueError("Category does not exist")
    finally:
        db.close()

    

