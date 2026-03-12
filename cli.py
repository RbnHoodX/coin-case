import sys

from case import Case
from config import Settings, VERSION


def parse_args(argv):
    args = {"command": None, "options": {}}
    if not argv:
        return args
    args["command"] = argv[0]
    i = 1
    while i < len(argv):
        if argv[i].startswith("--"):
            key = argv[i].lstrip("-")
            if i + 1 < len(argv) and not argv[i + 1].startswith("--"):
                args["options"][key] = argv[i + 1]
                i += 2
            else:
                args["options"][key] = True
                i += 1
        else:
            i += 1
    return args


def format_help():
    lines = [
        f"coin-case v{VERSION}",
        "",
        "Commands:",
        "  list          List all coins in the collection",
        "  add <name>    Add a new coin to the collection",
        "  tree          Display the coin hierarchy as a tree",
        "  export        Export the collection to a file",
        "  help          Show this help message",
    ]
    return "\n".join(lines)


def run(command, case, options=None):
    if options is None:
        options = {}
    if command == "list":
        coins = case.coins()
        for coin in coins:
            print(coin)
        return len(coins)
    elif command == "add":
        name = options.get("name", "Unnamed")
        parent_id = options.get("parent")
        if parent_id is not None:
            parent_id = int(parent_id)
        coin = case.create(name, parent_id=parent_id)
        print(f"Created: {coin}")
        return coin
    elif command == "tree":
        roots = case.roots()
        for root in roots:
            _print_tree(root)
        return len(roots)
    elif command == "help":
        print(format_help())
    else:
        print(f"Unknown command: {command}")
        return None


def _print_tree(coin, prefix="", is_last=True):
    connector = "\\-- " if is_last else "|-- "
    print(f"{prefix}{connector}{coin.name} (#{coin.id})")
    children = coin.children
    for i, child in enumerate(children):
        extension = "    " if is_last else "|   "
        _print_tree(child, prefix + extension, i == len(children) - 1)


def main():
    args = parse_args(sys.argv[1:])
    case = Case()
    if args["command"] is None:
        print(format_help())
        return
    run(args["command"], case, args["options"])


if __name__ == "__main__":
    main()
