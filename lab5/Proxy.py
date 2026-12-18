class BdActions:

    def __init__(self):
        self._items: list[str] = []

    def add_item(self, item: str) -> None:
        self._items.append(item)

    def remove_item(self, item: str) -> None:
        if item in self._items:
            self._items.remove(item)

    def read_items(self) -> None:
        for item in self._items:
            print(item)


class BdActionsProtected:

    def __init__(self, is_admin: bool, source: BdActions):
        self.is_admin = is_admin
        self._source = source

    def add_item(self, item: str) -> None:
        if not self.is_admin and len(item) > 10:
            print(f"not allowed {item}")
            return
        self._source.add_item(item)

    def remove_item(self, item: str) -> None:
        if not self.is_admin:
            print(f"not allowed {item}")
            return
        self._source.remove_item(item)

    def read_items(self) -> None:
        self._source.read_items()