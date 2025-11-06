class InsufficientFundsError(Exception):
    "Raised when a transaction exceeds the acc balance"
    pass
def withdraw(balance,amount):
    if amount>balance:
        raise InsufficientFundsError("Withdrawl amount exceeds available balance.")
    return balance-amount
try:
    account_balance = 350
    account_balance = withdraw(account_balance,100)
    print(account_balance)
except InsufficientFundsError as e:
    print(f"Error:{e}")
    
