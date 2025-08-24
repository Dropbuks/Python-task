import csv
from datetime import datetime

def log_action(func):
    def wrapper(*a, **k):
        r = func(*a, **k)
        with open("log.txt","a") as f:
            f.write(str(datetime.now())+" "+func.__name__+"\n")
        return r
    return wrapper

class Order:
    discount = 0
    def __init__(s):
        s.items = []

    @log_action
    def add_item_by_id(s, product_id, quantity):
        with open("products.csv") as f:
            r = csv.DictReader(f)
            for row in r:
                if row["id"] == str(product_id):
                    s.items.append(float(row["price"])*quantity)

    @log_action
    def calculate_total(s):
        t = sum(s.items)
        if Order.discount>0:
            t = t-(t*Order.discount/100)
        return t

    @classmethod
    def set_discount(c, p):
        c.discount = p

    @staticmethod
    def is_valid_product_id(product_id):
        with open("products.csv") as f:
            r = csv.DictReader(f)
            for row in r:
                if row["id"] == str(product_id):
                    return True
        return False
