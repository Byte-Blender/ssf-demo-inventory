# ssf-demo-inventory

A tiny Python inventory service used as the **demo repository** for the
[Small Software Factory](../Small_Software_Factory). An agent system reads issues
here, writes code and tests, and opens pull requests for review.

The code is intentionally imperfect so there is real work to do.

## Layout

```
inventory/
  models.py     # Item dataclass
  service.py    # inventory functions
tests/
  test_service.py
```

## Run the tests

```bash
pip install -r requirements.txt
pytest
```

## Demo scripts

```python
from inventory import Item, add_item, low_stock, total_value

items = [Item("Widget", 10, 2.5), Item("Gadget", 3, 9.99)]
add_item(items, "Bolt", 4, 0.25)
print(total_value(items))
print([i.name for i in low_stock(items)])
```
