from inventory import add_item, total_value, low_stock

def test_total_value():
  items = {}
  add_item(items, "bolt", 10, 0.5)
  add_item(items, "nut", 4, 0.25)
  assert total_value(items) == 6.0

def test_low_stock():
  items = {}
  add_item(items, "bolt", 10, 0.5)
  add_item(items, "nut", 4, 0.25)
  assert low_stock(items, 5) == ["nut"]

def test_low_stock_none():
  items = {}
  add_item(items, "bolt" 10, 0.5)
  assert low_stock(items, 5) == []
