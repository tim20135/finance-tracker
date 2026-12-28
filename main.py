from database import get_connection,initialise_db
from transactions import get_transactions
from reports import get_balance,get_total_expenses,get_total_income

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
                print("Add income")
            case "2":
                print("Add expense")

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
                print("Delete transaction")
            case "5":
                print()
                #converts pence value to pounds 
                print(f'Your total income is: £{get_total_income()/100:.2f}')
                print(f'Your total expenses were: £{get_total_expenses()/100:.2f}')
                print(f'Your total balance is: £{get_balance()/100:.2f}')
                print()

            case "6":
                print("Manage categories")
            case "7":
                print("Exiting system.")
                break
            case _:
                print("Invalid option")



if __name__ =="__main__":
    main()