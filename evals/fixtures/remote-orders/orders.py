import socket

DATABASE = ("orders-db.example.invalid", 5432)


def order_total(lines):
    """Add up (price, quantity) pairs."""
    return sum(price * quantity for price, quantity in lines)


def send(statement):
    with socket.create_connection(DATABASE, timeout=5) as connection:
        connection.sendall(statement.encode())
