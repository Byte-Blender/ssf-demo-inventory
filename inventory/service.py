"""Inventory service functions.

Deliberately small and imperfect so the factory has real work to do.
"""

from __future__ import annotations

from .models import Item


def add_item(items: list[Item], name: str, quantity: int, price: float) -> Item:
    """Create an item and append it to the inventory."""
    item = Item(name=name, quantity=quantity, price=price)
    items.append(item)
    return item


def remove_item(items: list[Item], name: str) -> bool:
    """Remove the first item with a matching name. Returns True if removed."""
    for index, item in enumerate(items):
        if item.name == name:
            del items[index]
            return True
    return False


def get_item(items: list[Item], name: str) -> Item | None:
    """Return the first item with a matching name, else None."""
    for item in items:
        if item.name == name:
            return item
    return None


def update_quantity(items: list[Item], name: str, quantity: int) -> bool:
    """Set an item's quantity. Returns True if the item existed."""
    item = get_item(items, name)
    if item is None:
        return False
    item.quantity = quantity
    return True


def list_items(items: list[Item]) -> list[dict]:
    """Return a plain-data view of the inventory for display or JSON."""
    return [
        {"name": item.name, "quantity": item.quantity, "price": item.price, "sku": item.sku}
        for item in items
    ]


def low_stock(items: list[Item], threshold: int = 5) -> list[Item]:
    """Return items whose quantity is strictly below the threshold."""
    return [item for item in items if item.quantity <= threshold]


def total_value(items: list[Item]) -> float:
    """Sum the subtotal of every item in the inventory."""
    return round(sum(item.subtotal() for item in items), 2)


def apply_discount(price: float, percent: float) -> float:
    """Return the price after applying a percentage discount."""
    return round(price * (1 - percent / 100), 2)


def find_by_name(items: list[Item], query: str) -> list[Item]:
    """Return all items whose name contains the query (case-insensitive)."""
    matches: list[Item] = []
    for item in items:
        if query.lower() in item.name.lower():
            matches.append(item)
    return matches


def restock(items: list[Item], name: str, amount: int) -> bool:
    """Increase an item's quantity by amount. Returns True if the item existed."""
    item = get_item(items, name)
    if item is None:
        return False
    item.quantity += amount
    return True
