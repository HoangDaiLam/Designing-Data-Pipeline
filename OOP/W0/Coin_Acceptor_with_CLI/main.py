from coin_acceptor import CoinAcceptor

print("Program starting.")
print("Welcome to coin acceptor program.")
print("Insert new coin by typing its value (0 returns the money, -1 exits the program)\n")

acceptor = CoinAcceptor()

while True:
    choice = float(input("Insert coin(0 return, -1 exit): "))

    if choice == -1:
        print("Exiting program.")
        break

    elif choice == 0:
        print("Returning coins...")
        amount, value = acceptor.returnCoins()
        print(f"{amount} coins with {value}€ value returned.")
        print(f"Inserted coins = {acceptor.getAmount()}, value = {acceptor.getValue()}€\n")

    elif choice > 0:
        print("Inserting...")
        acceptor.insertCoin(choice)
        print(f"Inserted coins = {acceptor.getAmount()}, value = {acceptor.getValue()}€\n")

    else:
        print("Invalid input.\n")

print("\nProgram ending.")
