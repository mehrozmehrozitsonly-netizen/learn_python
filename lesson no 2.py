account_balance = 2000
user_input = input("How much does the item cost? ")
purchase_amount = int(user_input)
print("--- AI Fanancial Assistant checking  Transaction ---")
if purchase_amount > account_balance:
    print("[X] Transaction Denied: Insufficient funds.")
else:
    print("[OK] Transaction Approved!")
    account_balance = account_balance - purchase_amount
    print("New Account Balance: $" + str(account_balance))
    print("--- Check Complete ---")