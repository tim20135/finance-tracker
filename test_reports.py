import unittest
from database import initialise_db,get_connection
from transactions import check_amount,check_type,check_date,add_transaction,get_transactions,delete_transaction
from categories import add_category
from reports import get_total_expenses,get_total_income,get_balance

class TestReports(unittest.TestCase):
    def setUp(self):
        initialise_db("test_finance.db")
        self.db=get_connection("test_finance.db")
        self.db.execute("""
        DELETE
        FROM transactions
        """)
        self.db.execute("""
        DELETE
        FROM categories
                """)
        self.db.commit()

    def tearDown(self):
        self.db.close()

    def test_total_income(self):
        add_transaction(5000,"income",None,"money","2026-12-18","test_finance.db")
        add_transaction(3000,"income",None,"money","2026-12-18","test_finance.db")
        self.assertEqual(8000,get_total_income("test_finance.db"))

    def test_total_expense(self):
        add_transaction(2500,"expense",None,"money","2026-12-18","test_finance.db")
        add_transaction(1500,"expense",None,"money","2026-12-18","test_finance.db")
        self.assertEqual(4000,get_total_expenses("test_finance.db"))

    def test_balance(self):
        add_transaction(10000,"income",None,"money","2026-12-18","test_finance.db")
        add_transaction(5000,"income",None,"money","2026-12-18","test_finance.db")
        add_transaction(3000,"expense",None,"money","2026-12-18","test_finance.db")
        add_transaction(2000,"expense",None,"money","2026-12-18","test_finance.db")
        self.assertEqual(10000,get_balance("test_finance.db"))

    def test_balance_empty(self):
        self.assertEqual(0,get_total_income("test_finance.db"))
        self.assertEqual(0,get_total_expenses("test_finance.db"))
        self.assertEqual(0,get_balance("test_finance.db"))

if __name__ == "__main__":
    unittest.main()