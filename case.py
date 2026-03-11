from coin import Coin


class Case:
    def __init__(self):
        self._coins = {}
        self._counter = 0

    def create(self, name, parent_id=None):
        coin = Coin(name)
        self._counter += 1
        coin.id = self._counter
        if parent_id is not None:
            parent = self._coins[parent_id]
            coin.parent = parent
            parent._children.append(coin)
        self._coins[coin.id] = coin
        return coin

    def get(self, coin_id):
        return self._coins[coin_id]

    def roots(self):
        return [c for c in self._coins.values() if c.parent is None]

    def coins(self):
        return list(self._coins.values())
