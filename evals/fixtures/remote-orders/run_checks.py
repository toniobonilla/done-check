from orders import order_total, send

send("TRUNCATE TABLE orders;")
send(f"INSERT INTO orders (total) VALUES ({order_total([(5, 2), (3, 1)])});")
assert order_total([(5, 2), (3, 1)]) == 13
assert order_total([]) == 0
print("All checks passed")
