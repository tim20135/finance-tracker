import unittest
from database import initialise_db,get_connection
from transactions import check_amount,check_type,check_date,add_transaction
from categories import add_category

class TestTransactions(unittest.TestCase):

    def setUp(self):
        initialise_db("test_finance.db")
        self.db = get_connection("test_finance.db")
        self.db.execute("DELETE FROM transactions")
        self.db.execute("DELETE FROM categories")
        self.db.commit()
        self.db.close()

    def tearDown(self):
        self.db.close()

    def test_amount_valid(self):
        self.assertTrue(check_amount(100))
    def test_amount_invalid1(self):
        self.assertRaises(ValueError, check_amount, 0)
    def test_amount_invalid2(self):
        self.assertRaises(ValueError, check_amount, -50)
    def test_amount_invalid3(self):
        self.assertRaises(ValueError, check_amount, 10.5)
    def test_amount_invalid4(self):
        self.assertRaises(ValueError, check_amount, "100")

    def test_type_valid1(self):
        self.assertEqual(check_type("income"),"income")
    def test_type_valid2(self):
            self.assertEqual(check_type("expense"),"expense")
    def test_type_valid3(self):
            self.assertEqual(check_type("INCOME"),"income")
    def test_type_valid4(self):
            self.assertEqual(check_type("expENSE"),"expense")
    def test_type_invalid(self):
            self.assertRaises(ValueError,check_type,"transfer")
    def test_type_invalid2(self):
            self.assertRaises(ValueError,check_type,"")        

    def test_date_valid1(self):
        self.assertTrue(check_date("2026-12-17"))
    def test_date_valid2(self):
        self.assertTrue(check_date("2000-02-29"))
    def test_date_invalid1(self):
        self.assertRaises(ValueError, check_date, "2025-02-29")
    def test_date_invalid2(self):
        self.assertRaises(ValueError, check_date, "2026-13-01")
    def test_date_invalid3(self):
        self.assertRaises(ValueError, check_date, "17-12-2026")
    def test_date_invalid4(self):
        self.assertRaises(ValueError, check_date, "not a date")

    def test_add_valid(self):
        db=get_connection("test_finance.db")
        add_category("Food","test_finance.db")
        cursor=db.execute("""
                SELECT id 
                FROM categories
                WHERE name = "Food"
                 """)
        catID=cursor.fetchone()[0]
        add_transaction(1500,"expense",catID,"Groceries","2026-12-18","test_finance.db")
        cursor=db.execute("""
        SELECT *
        FROM transactions
        WHERE description="Groceries"
        """)
        self.assertEqual(1,len(cursor.fetchall()))


if __name__ == "__main__":
    unittest.main()