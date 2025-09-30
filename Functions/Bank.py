def Bank_account(initial_balance=0):
    balance=initial_balance
    def account(action,amount=0):
        nonlocal balance
        if action=="deposit":
            balance+=amount
            return balance
        elif action=="withdraw":
            if amount<=balance:
                balance-=amount
                return balance
            else:
                return "Insufficient balance"
        else:
            return "Invalid action"
    return account
# Example usage:
Bank_account_instance=Bank_account(100)
print(Bank_account_instance("deposit",50))  # 150   
print(Bank_account_instance("withdraw",30)) # 120
print(Bank_account_instance("withdraw",200)) # Insufficient balance
