import math


def calculate_discount(price, discount_percent):
    if discount_percent > 50:
        discount_percent = 50
    discount_amount = price * (discount_percent / 100)
    return price - discount_amount


def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True


class ShoppingCart:
    def __init__(self):
        self.items = []

    def add_item(self, name, price, quantity=1):
        self.items.append({"name": name, "price": price, "quantity": quantity})

    def remove_item(self, name):
        self.items = [item for item in self.items if item["name"] != name]

    def total(self):
        return sum(item["price"] * item["quantity"] for item in self.items)


def fetch_user_data(user_id, database):
    for record in database:
        if record["id"] == user_id:
            return record
    return None


def merge_dicts(dict1, dict2):
    result = dict1.copy()
    result.update(dict2)
    return result