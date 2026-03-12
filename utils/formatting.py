from config import Settings


def format_coin(coin, show_id=True):
    if show_id:
        return f"#{coin.id}: {coin.name}"
    return coin.name


def format_tree(case, root_id=None, indent=0, show_ids=True):
    lines = []
    if root_id is not None:
        root = case.get(root_id)
        _build_tree_lines(root, lines, "", True, show_ids)
    else:
        roots = case.roots()
        for i, root in enumerate(roots):
            _build_tree_lines(root, lines, "", i == len(roots) - 1, show_ids)
    return "\n".join(lines)


def _build_tree_lines(coin, lines, prefix, is_last, show_ids):
    connector = "\\-- " if is_last else "|-- "
    label = f"{coin.name} (#{coin.id})" if show_ids else coin.name
    lines.append(f"{prefix}{connector}{label}")
    children = coin.children
    for i, child in enumerate(children):
        extension = "    " if is_last else "|   "
        _build_tree_lines(child, lines, prefix + extension, i == len(children) - 1, show_ids)


def format_table(coins, columns=None):
    if columns is None:
        columns = ["id", "name"]
    rows = []
    header = " | ".join(col.upper() for col in columns)
    rows.append(header)
    rows.append("-" * len(header))
    for coin in coins:
        values = []
        for col in columns:
            val = getattr(coin, col, "")
            values.append(str(val))
        rows.append(" | ".join(values))
    return "\n".join(rows)


def truncate(text, max_length=40):
    if len(text) <= max_length:
        return text
    return text[:max_length - 3] + "..."
