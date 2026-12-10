# fintech Company 

# ======= CUSTOMER INFORMATION ========
customer = {
    "name": "nahid",
    "account_number": "ACC1001",
    "account_type": "saving",
    "currency": "euro"
}
#==== TRANSACTION DATABASE ====
transaction = [
    {"transaction_id" : "TXN001",
     "type" : "deposit",
     "amount" : 1000.00,
     "description": "Initial Deposit"
     },
{"transaction_id" : "TXN002",
     "type" : "deposit",
     "amount" : 500.00,
     "description": "Monthly saving"

},
{
    "transaction_id" : "TXN002",
     "type" : "deposit",
     "amount" : 200.00,
     "description": "ATM withdrawal"
},
{
    "transaction_id" : "TXN002",
     "type" : "deposit",
     "amount" : 300.00,
     "description": "Additional Deposit"
},
]

#======== BALANCE CALCULATION ========
def calculate_balance():
    balance = 0.0
    for item in transaction:
        if item["type"] == "deposit":
            balance += item["amount"]
        elif item["type"] == "withdrawal":
            balance -= item["amount"] 
    return balance

#======== TRANSACTION HOSTORY ========
def display_transaction():
    print("\nTRANSACTION HISTORY")
    print("-----------------------------------------")

    for item in transaction :
        print("transaction ID:" ,
              item["transaction_id"])
        print("type:",
              item["type"].upper())
        print("Amount:",
              customer["currency"],
              item["amount"])
        print("Description:",
              item["description"])
        print("--------------------------------------")
#--------ACCOUNT SAMMARY --------
def account_sammary():
    balance = calculate_balance()
    print("\n")
    print("================")
    print("Fintech Company")
    print("================")
print("customer Name:",
      customer["name"])
print("Account Number:",
      customer["account_number"])
print("Account type:",
      customer["currency"])
print("-----------------------------------------------")
print("customer Balance:",
      customer["currency"],
      f"{calculate_balance():.2f}")
print("-----------------------------------------------")
print("total transaction:",
      len(transaction))
print("Account Status: Active")
print("================")
#---------------------- MAIN APPLICATION ----------------------
def main():
    print("\nstarting Fintech Company Application...")
    account_sammary()
    display_transaction()
    print("\nApplication executed succesfully.")
    print("Fintech Company Demo Completed.")
#----------------------APPLICATION ENTRY POINT ------------------
if __name__ == " _main_":
    main()

    