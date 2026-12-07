# inventory-service

## usage

from inventory import add_item, low_stock

items = {}
add_item(items, "bolt", 10, 0.5)
print(low_stock(items, 5))
