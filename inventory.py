def add_item(items, name, quantity, price):
  items[name] = {"quantity": quantity, "price": price}
  return items

def total_value(items):
  return round(sum(i["quantity"] * i ["price"] for i in items.values()), 2)

def low_stock(items, threshold=5):
  return [name for name, i in items.items() if i["quantity"] <= threshold] 
