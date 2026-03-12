from config import MAX_COLLECTION_SIZE


def validate_name(name):
    if not isinstance(name, str):
        raise TypeError("name must be a string")
    stripped = name.strip()
    if not stripped:
        raise ValueError("name cannot be empty or whitespace")
    if len(stripped) > 200:
        raise ValueError("name exceeds maximum length of 200 characters")
    return stripped


def validate_parent_id(parent_id, case):
    if parent_id is None:
        return None
    if not isinstance(parent_id, int):
        raise TypeError("parent_id must be an integer")
    try:
        case.get(parent_id)
    except KeyError:
        raise ValueError(f"parent coin with id {parent_id} does not exist")
    return parent_id


def is_positive_int(value):
    return isinstance(value, int) and value > 0


def sanitize_name(name):
    if not isinstance(name, str):
        return ""
    return name.strip().title()


def check_collection_size(case):
    count = len(case.coins())
    if count >= MAX_COLLECTION_SIZE:
        raise ValueError(
            f"collection is full ({count}/{MAX_COLLECTION_SIZE})"
        )
    return count
