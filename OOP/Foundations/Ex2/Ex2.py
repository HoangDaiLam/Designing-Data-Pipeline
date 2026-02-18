#Requirements (Constructor & Object State) - Task: Build a BankAccount Class
"""
Create a BankAccount class with:
- Attributes: account_number, owner_name, balance (starts at 0)
- Method: deposit(amount) - adds money
- Method: withdraw(amount) - removes money (if sufficient balance)
- Method: get_balance() - returns current balance
- Method: transfer(amount, other_account) - transfer to another account

Rules:
- Cannot withdraw more than balance
- Cannot deposit/withdraw negative amounts
- Transfer must update both accounts
"""
#Test case
'''
# 1. Create two accounts
acc1 = BankAccount("12345", "Alice")
acc2 = BankAccount("67890", "Bob")

# 2. Deposit money
acc1.deposit(1000)
acc2.deposit(500)

# 3. Withdraw money
acc1.withdraw(200)  # Should work
acc1.withdraw(2000)  # Should fail/error

# 4. Transfer money
acc1.transfer(300, acc2)
print(acc1.get_balance())  # Should be 500
print(acc2.get_balance())  # Should be 800

# 5. Edge cases
acc1.deposit(-100)  # Should not work
acc1.withdraw(0)    # What should happen?
'''
#Challenge
'''
What happens if you transfer to the same account?
Should get_balance() be a method or could it be a direct attribute access?
Add a transaction history feature
Add overdraft protection with a limit
'''
#Success Criteria
'''
Proper initialization with __init__
Understands object state (each account has its own balance)
Methods can modify object state
Validation prevents invalid operations
'''