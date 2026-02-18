class CoinAcceptor:
    def __init__(self):
        self.__amount = 0
        self.__value = 0.0   # Not used in this basic version, but included as required

    def insertCoin(self) -> None:
        self.__amount += 1

    def getAmount(self) -> int:
        return self.__amount

    def returnCoins(self) -> int:
        returned = self.__amount
        self.__amount = 0
        return returned
