"""Tests for the inventory service."""

from __future__ import annotations

import pytest

from inventory.models import Item
from inventory.service import (
    add_item,
    apply_discount,
    find_by_name,
    get_item,
    list_items,
    low_stock,
    remove_item,
    restock,
    total_value,
    update_quantity,
)


@pytest.fixture()
def inventory():
    return [
        Item(name="Widget", quantity=10, price=2.5, sku="W-1"),
        Item(name="Gadget", quantity=3, price=9.99, sku="G-1"),
        Item(name="Gizmo", quantity=0, price=14.0, sku="Z-1"),
    ]


def test_add_and_get_item():
    items: list[Item] = []
    created = add_item(items, "Bolt", 4, 0.25)
    assert created.name == "Bolt"
    assert get_item(items, "Bolt") is created


def test_remove_item():
    items = [Item("Bolt", 4, 0.25)]
    assert remove_item(items, "Bolt") is True
    assert items == []
    assert remove_item(items, "Bolt") is False


def test_update_quantity():
    items = [Item("Bolt", 4, 0.25)]
    assert update_quantity(items, "Bolt", 7) is True
    assert items[0].quantity == 7
    assert update_quantity(items, "Missing", 1) is False


def test_list_items_is_plain_data():
    data = list_items([Item("Bolt", 4, 0.25, sku="B-1")])
    assert data == [{"name": "Bolt", "quantity": 4, "price": 0.25, "sku": "B-1"}]


def test_low_stock_excludes_well_stocked(inventory):
    names = {item.name for item in low_stock(inventory, threshold=5)}
    assert names == {"Gadget", "Gizmo"}


def test_low_stock_boundary():
    # Item at threshold (5) should be excluded; item one below (4) should be included.
    items = [
        Item(name="AtThreshold", quantity=5, price=1.0),
        Item(name="BelowThreshold", quantity=4, price=1.0),
    ]
    result = low_stock(items, threshold=5)
    assert len(result) == 1
    assert result[0].name == "BelowThreshold"


def test_total_value(inventory):
    # 10*2.5 + 3*9.99 + 0*14.0 = 25.0 + 29.97 = 54.97
    assert total_value(inventory) == 54.97


def test_apply_discount():
    assert apply_discount(100.0, 10) == 90.0
    assert apply_discount(29.99, 50) == 14.99


def test_find_by_name_is_case_insensitive(inventory):
    assert [item.name for item in find_by_name(inventory, "GAD")] == ["Gadget"]
    assert [item.name for item in find_by_name(inventory, "z")] == ["Gizmo"]


def test_restock():
    items = [Item("Bolt", 4, 0.25)]
    assert restock(items, "Bolt", 6) is True
    assert items[0].quantity == 10
    assert restock(items, "Missing", 1) is False


def test_subtotal_rounds():
    assert Item("X", 3, 0.1).subtotal() == 0.3
