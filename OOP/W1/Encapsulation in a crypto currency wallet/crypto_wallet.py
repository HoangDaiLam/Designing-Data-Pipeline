class CryptoWallet:
    def __init__(self, walletId: str):
        self.__walletId = walletId
        self.__balance = 0.0
        self.__history = []

    def deposit(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        self.__balance += amount
        self.__history.append(f"Deposited {amount} coins")

    def withdraw(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("Withdraw amount must be positive.")
        if amount > self.__balance:
            raise ValueError("Insufficient balance.")
        self.__balance -= amount
        self.__history.append(f"Withdrew {amount} coins")

    def getBalance(self) -> float:
        return self.__balance

    def getHistory(self) -> list[str]:
        return self.__history.copy()

    def getWalletId(self) -> str:
        return self.__walletId
