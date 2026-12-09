import re
import json
from typing import Any, Dict, List


ORDER_PATTERN = re.compile(
    r'Order #(?P<order_id>\d+)\s*'
    r'Customer:\s*(?P<customer>.*?)\s*'
    r'Email:\s*(?P<email>\S+)\s*'
    r'Phone:\s*(?P<phone>\S+)\s*'
    r'Product:\s*(?P<product>.*?)\s*'
    r'Price:\s*(?P<price>\d+)\s*UAH\s*'
    r'Discount:\s*(?P<discount>\d+)%'
)


def parse_orders(data: str) -> List[Dict[str, Any]]:
    """текст замовлень у список словників"""
    orders = []
    for match in ORDER_PATTERN.finditer(data):
        order = match.groupdict()
        order['order_id'] = int(order['order_id'])
        order['price'] = int(order['price'])
        order['discount'] = int(order['discount'])
        orders.append(order)
    return orders


def count_orders(orders: List[Dict[str, Any]]) -> int:
    """повертає загальну кількість замовлень"""
    return len(orders)


def most_expensive_order(orders: List[Dict[str, Any]]) -> Dict[str, Any]:
    """знаходить замовлення з найбільшою ціною"""
    return max(orders, key=lambda x: x['price'])


def average_price(orders: List[Dict[str, Any]]) -> float:
    """обчислює серебню ціну замовлення"""
    return sum(o['price'] for o in orders) / len(orders)


def total_discount_amount(orders: List[Dict[str, Any]]) -> float:
    """загальну суму знижок"""
    return sum(o['price'] * o['discount'] / 100 for o in orders)


def gmail_customers(orders: List[Dict[str, Any]]) -> List[str]:
    """повертає список клієнтів, які використовують gmail"""
    return [o['customer'] for o in orders if 'gmail.com' in o['email']]


def export_to_json(orders: List[Dict[str, Any]], path='orders.json') -> None:
    """експортує список в json"""
    with open(path, 'w', encoding='utf-8') as file:
        json.dump(orders, file, indent=4, ensure_ascii=False)


if __name__ == '__main__':
    data = """
    Order #10001
    Customer: Maks Smith
    Email: maks@gmail.com
    Phone: +380501234567
    Product: Laptop
    Price: 35000 UAH
    Discount: 10%
    Order #10002
    Customer: Sasha Smith
    Email: sasha@example.com
    Phone: 0671234567
    Product: Smartphone
    Price: 18000 UAH
    Discount: 5%
    Order #10003
    Customer: Masha Smith
    Email: masha@gmail.com
    Phone: 0509876543
    Product: Monitor
    Price: 12000 UAH
    Discount: 15%
    """


    orders = parse_orders(data)


    print(f"кількість замовлень {count_orders(orders)}")

    expensive = most_expensive_order(orders)
    print(f"найдорожче замовлення {expensive['product']} ({expensive['price']} грн)")

    print(f"середня ціна {average_price(orders):.2f} грн")

    print(f"сума знижок {total_discount_amount(orders):.2f} грн")

    print(f"клієнти з Gmail {gmail_customers(orders)}")

    export_to_json(orders)
    print("перенесено у файл orders.json")