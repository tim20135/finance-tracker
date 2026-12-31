from database import get_connection,initialise_db
from transactions import get_transactions,delete_transaction,add_transaction
from reports import get_balance,get_total_expenses,get_total_income
from categories import get_categories,add_category

def main():
    initialise_db()
    while True:
        print("""
        ========== PERSONAL FINANCE TRACKER ==========

        1. Add income
        2. Add expense
        3. View transactions
        4. Delete transaction
        5. View financial summary
        6. Manage categories
        7. Exit

        =============================================

        """)
        #expecting just an integer
        choice=input("Select an option : ").strip()
        match choice:
            case "1":
                transaction_ui("income")

            case "2":
                transaction_ui("expense")

            case "3":
                transactions=get_transactions()
                if len(transactions)!=0:
                    #spaces intentional for formatting
                    print("""
                    ID   Amount (£)   Type      Category   Description          Date
                    =================================================================
                    """)
                    for transaction in transactions:
                        #left align fields for better readability
                        print(f'{transaction[0]:<5} {transaction[1]/100:<11.2f} {transaction[2]:<10} {str(transaction[3] or "N/A"):<11} {transaction[4]:<21} {transaction[5]}')
                else:
                    print("No transactions recorded.")

            case "4":
                transID= input("Input ID of transaction to delete: ")
                #checks whether input is an integer and is positive
                try:
                    transID=int(transID)
                    if transID<=0:
                        print("ID should be positive")
                        raise ValueError
                except ValueError:
                    print("Invalid ID.")
                    continue
                #checks whether the id resulted in a successful deletion
                success= delete_transaction(transID)
                if success:
                    print("Transaction successfully deleted.")
                else:
                    print("Transaction was not found.")
            case "5":
                print()
                #converts pence value to pounds 
                print(f'Your total income is: £{get_total_income()/100:.2f}')
                print(f'Your total expenses were: £{get_total_expenses()/100:.2f}')
                print(f'Your total balance is: £{get_balance()/100:.2f}')
                print()

            case "6":
                while True:
                    print("""
                    =======================
                    1. View categories
                    2. Add category
                    3. Return to main menu
                    =======================
                    """)
                    selection=input().strip()
                    match selection:
                        case "1":
                            categories=get_categories()
                            #prints out all of the category ids and names
                            if not categories:
                                print("No categories found")
                            else:
                                for category in categories:
                                    print(f'{category[0]} {category[1]}')

                        case "2":
                            category_name=input("Input new category name: ").strip()
                            if not category_name:
                                print("Category name cannot be empty.")
                                continue
                            #returns true or false depending on success
                            success=add_category(category_name)
                            if success:
                                print("Category successfully added.")
                            else:
                                print("Category already exists.")

                        case "3":
                            break

                        case "":
                            print("Input is empty.")
                        case _:
                            print("Invalid input.")    
                    
            case "7":
                print("Exiting system.")
                break
            case _:
                print("Invalid option")

def transaction_ui(transaction_type):
    #user inputs required info
    data=input("""
    Input transaction info:
    [Amount(pence), Date]
    ==========================================================================

    """)

    #optional transaction info
    category=(input("""
    Input Category ID (optional): 
    """).strip() or None)
    description=(input("""
    Input Transaction description (optional): 
                    """).strip() or None)

    #checks if the user passed in three words for required info
    fields=data.split()
    if len(fields)!=2:
        print("Input is expected: Amount, then Date.")
        return

    try:
        #attempt to add transaction
        fields[0]=int(fields[0])
        if category!=None:
            category=int(category)
        add_transaction(fields[0],transaction_type,category,description,fields[1])

        #if date, type, or category are invalid
    except ValueError as e:
        print(e)

        #if amount is not an integer
    except TypeError:
        print("Invalid input.")
    else:
        print("Transaction added successfully.")


if __name__ =="__main__":
    main()