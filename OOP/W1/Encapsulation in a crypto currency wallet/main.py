from crypto_wallet import CryptoWallet

wallets = {}

print("Program starting.")

while True:
    print("\nMenu:")
    print("1 - Create Wallet")
    print("2 - Deposit")
    print("3 - Withdraw")
    print("4 - Check Balance")
    print("5 - Transaction History")
    print("0 - Exit")

    choice = input("Your choice: ")

    if choice == "1":
        walletId = input("Enter new wallet ID: ")
        if walletId in wallets:
            print("Wallet already exists.")
        else:
            wallets[walletId] = CryptoWallet(walletId)
            print(f"Wallet '{walletId}' created.")

    elif choice == "2":
        walletId = input("Wallet ID: ")
        if walletId not in wallets:
            print("Wallet not found.")
            continue
        amount = float(input("Deposit amount: "))
        try:
            wallets[walletId].deposit(amount)
            print("Deposit successful.")
        except ValueError as e:
            print(e)

    elif choice == "3":
        walletId = input("Wallet ID: ")
        if walletId not in wallets:
            print("Wallet not found.")
            continue
        amount = float(input("Withdraw amount: "))
        try:
            wallets[walletId].withdraw(amount)
            print("Withdrawal successful.")
        except ValueError as e:
            print(e)

    elif choice == "4":
        walletId = input("Wallet ID: ")
        if walletId not in wallets:
            print("Wallet not found.")
            continue
        print(f"Balance: {wallets[walletId].getBalance()} coins")

    elif choice == "5":
        walletId = input("Wallet ID: ")
        if walletId not in wallets:
            print("Wallet not found.")
            continue
        history = wallets[walletId].getHistory()
        if not history:
            print("No transactions yet.")
        else:
            print("\nTransaction History:")
            for h in history:
                print("-", h)

    elif choice == "0":
        print("Program ending.")
        break

    else:
        print("Invalid choice.")
