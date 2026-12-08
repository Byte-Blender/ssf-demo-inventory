"""Inventory domain models."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class Item:
    """A single inventory item."""

    name: str
    quantity: int
    price: float
    sku: str = ""

    def subtotal(self) -> float:
        """Total value of this line: quantity * unit price."""
        return round(self.quantity * self.price, 2)
