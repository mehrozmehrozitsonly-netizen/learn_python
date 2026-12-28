account_balance = 1500
purchase_amount = 1200
is_essential_item = True
print("--- AI Financial Assistant Checking Transaction ---")
if purchase_amount > account_balance:
    print("[X] Transaction Denied: Insufficient funds.")
elif purchase_amount <= account_balance and is_essential_item == True:
    print("[OK] Transaction Approved! This is an essantial purchase.")
    account_balance = account_balance - purchase_amount
    print("New Account Balance: $" +str(account_balance))
else:
    print("[!] Warning: You have enough money, but this is a luxury item.")
    print("Recommendation: Sleep on it for 24 hours before buying!")
    print("--- Check Complete ---")