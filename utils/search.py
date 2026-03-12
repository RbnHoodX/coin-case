def find_by_name(case, pattern):
    pattern_lower = pattern.lower()
    return [c for c in case.coins() if pattern_lower in c.name.lower()]


def find_ancestors(coin):
    ancestors = []
    current = coin.parent
    while current is not None:
        ancestors.append(current)
        current = current.parent
    return ancestors


def find_descendants(coin):
    result = []
    stack = list(coin.children)
    while stack:
        current = stack.pop()
        result.append(current)
        stack.extend(current.children)
    return result


def depth(coin):
    d = 0
    current = coin.parent
    while current is not None:
        d += 1
        current = current.parent
    return d


def find_leaves(case):
    return [c for c in case.coins() if not c.children]


def find_roots_with_children(case):
    return [c for c in case.roots() if c.children]


def subtree_size(coin):
    return 1 + sum(subtree_size(child) for child in coin.children)
