from coin import Coin
from case import Case


def coin_to_dict(coin):
    parent_id = coin.parent.id if coin.parent is not None else None
    return {
        "id": coin.id,
        "name": coin.name,
        "parent_id": parent_id,
    }


def case_to_dict(case):
    coins = []
    for coin in case.coins():
        coins.append(coin_to_dict(coin))
    return {"coins": coins}


def coin_from_dict(data):
    coin = Coin(name=data.get("name", ""))
    coin.id = data.get("id", 0)
    return coin


def case_from_dict(data):
    case = Case()
    coin_data = data.get("coins", [])
    id_map = {}
    for entry in coin_data:
        coin = Coin(name=entry.get("name", ""))
        coin.id = entry.get("id", 0)
        id_map[coin.id] = (coin, entry.get("parent_id"))
        case._coins[coin.id] = coin
        if coin.id > case._counter:
            case._counter = coin.id
    for coin_id, (coin, parent_id) in id_map.items():
        if parent_id is not None and parent_id in id_map:
            parent_coin = id_map[parent_id][0]
            coin.parent = parent_coin
            parent_coin._children.append(coin)
    return case
