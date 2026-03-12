VERSION = "0.3.1"

MAX_COLLECTION_SIZE = 10000

DEFAULT_COIN_NAME = "Unnamed"

SUPPORTED_EXPORT_FORMATS = ["text", "csv", "json"]


class Settings:
    show_ids = True
    show_tree_lines = True
    page_size = 50
    sort_ascending = True

    def __init__(self, **kwargs):
        for key, value in kwargs.items():
            if hasattr(self, key):
                setattr(self, key, value)
            else:
                raise ValueError(f"unknown setting: {key}")

    def as_dict(self):
        return {
            "show_ids": self.show_ids,
            "show_tree_lines": self.show_tree_lines,
            "page_size": self.page_size,
            "sort_ascending": self.sort_ascending,
        }
