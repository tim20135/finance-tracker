from transactions import add_transaction, get_transactions
from categories import add_category, get_categories

#AI GENERATED


# 1. Add a category
add_category("Entertainment")

# 2. Retrieve and print all categories
categories = get_categories()

print("Categories:")
for category_id, name in categories:
    print(f"ID: {category_id}, Name: {name}")

# 3. Find the ID of Entertainment
entertainment_id = None

for category_id, name in categories:
    if name == "Entertainment":
        entertainment_id = category_id
        break

if entertainment_id is None:
    raise ValueError("Entertainment category was not found")

# 4. Add an expense of £12.50
add_transaction(
    1250,                 # Amount in pence
    "expense",            # Transaction type
    entertainment_id,     # Category ID
    "Cinema ticket",      # Description
    "2026-12-15"          # Date
)

# 5. Retrieve and print all transactions
transactions = get_transactions()

print("\nTransactions:")
for transaction in transactions:
    print(transaction)