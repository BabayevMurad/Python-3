from dataclasses import dataclass
from functools import reduce
import pandas as pd
import decimal

# Read Excel file
df = pd.read_excel('session6_homework_inventory.xlsx')

@dataclass
class InventoryItem:
    name: str
    qty: int
    price: decimal.Decimal

    def __post_init__(self):
        if self.qty < 0 or self.price < 0:
            raise ValueError(f"Invalid data for {self.name}: qty={self.qty}, price={self.price}")

inventory_items = [InventoryItem(**row.to_dict()) for _, row in df.iterrows()]

class Warehouse:
    __slots__ = ("__items",)

    def __init__(self, items: list[InventoryItem]):
        self.__items = {item.name: item for item in items}

    @property
    def items(self) -> dict[str, InventoryItem]:
        return self.__items

    def add_item(self, item: InventoryItem):
        if item.name in self.__items:
            self.__items[item.name].qty += item.qty
        else:
            self.__items.update({item.name: item})

    def remove_item(self, name):
        if name in self.__items[name]:
            self.__items[name].qty -= 1
        else:
            raise ValueError(f"Item {name} not found")

    def total_value(self) -> decimal.Decimal:
        return reduce(lambda total, price: total + price['price'],self.__items , decimal.Decimal('0'))