from database import get_connection,initialise_db
from transactions import get_transactions,delete_transaction,add_transaction
from reports import get_balance,get_total_expenses,get_total_income
from categories import get_categories,add_category
import unittest

class TestUI(unittest.TestCase):

    def setUp(self):
        initialise_db("test_finance.db")
        self.db = get_connection("test_finance.db")

        self.db.execute("DELETE FROM transactions")
        self.db.execute("DELETE FROM categories")
        self.db.commit()

    def tearDown(self):
        self.db.close()

    def test_expense(self):

        # Add category
        success = add_category("Food", "test_finance.db")
        self.assertTrue(success)

        #Get category ID
        cursor = self.db.execute(
            "SELECT id FROM categories WHERE name = ?",
            ("Food",)
        )
        category_id = cursor.fetchone()[0]
        #Add expense
        add_transaction(
            2550,
            "expense",
            category_id,
            "Groceries",
            "2026-12-31",
            "test_finance.db"
        )

        #Check transaction was added
        transactions = get_transactions("test_finance.db")

        self.assertEqual(len(transactions), 1)
        self.assertEqual(transactions[0][1], 2550)
        self.assertEqual(transactions[0][3], "Food")

        # Get expenses and balance
        self.assertEqual(
            get_total_expenses("test_finance.db"),
            2550
        )
        self.assertEqual(
            get_balance("test_finance.db"),
            -2550
        )

        #Delete transaction
        transaction_id = transactions[0][0]
        success = delete_transaction(
            transaction_id,
            "test_finance.db"
        )
        self.assertTrue(success)

        # Check if transaction was deleted
        self.assertEqual(get_transactions("test_finance.db"), [])
        self.assertEqual(get_total_expenses("test_finance.db"), 0)
        self.assertEqual(get_balance("test_finance.db"), 0)

if __name__ == "__main__":
    unittest.main()