import re
from datetime import datetime


def validate_email(email: str) -> bool:
    """перевіряє чи є рядок правильною адресою"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.fullmatch(pattern, email))


def validate_phone(phone: str) -> bool:
    """перевіряє номер телефону"""
    pattern = r'^(\+380|380|0)\d{9}$'
    return bool(re.fullmatch(pattern, phone))


def validate_date(date_str: str) -> bool:
    """перевіряє дати у форматі DD/MM/YYYY"""
    if not re.fullmatch(r'\d{2}\.\d{2}\.\d{4}', date_str):
        return False
    try:
        datetime.strptime(date_str, '%d/%m/%Y')
        return True
    except ValueError:
        return False


def validate_username(username: str) -> bool:
    """перевіряє ім'я"""
    pattern = r'^[a-zA-Z][a-zA-Z0-9_]{4,19}$'
    return bool(re.fullmatch(pattern, username))


def validate_ip(ip: str) -> bool:
    """перевіряє чи є рядок правильною IPv4-адресою"""
    pattern = r'^((25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)\.){3}(25[0-5|2[0-4][0-9]|[01]?[0-9][0-9]?)$'
    return bool(re.fullmatch(pattern, ip))


if __name__ == '__main__':
    print("email")
    emails = [
        "test@example.com", "user.name+tag@domain.co.uk", "invalid@", "@invalid.com",
        "a@b.c", "user@sub.domain.com", "user@domain", "user space@domain.com",
        "user@domain.c", "user@123.456"
    ]
    for email in emails:
        print(f"{email}: {validate_email(email)}")

    print("phone")
    phones = [
        "+380501234567", "380501234567", "0501234567", "+38050123456",
        "3805012345678", "05012345678", "+380 (50) 123-45-67",
        "501234567", "+1234567890", "0000000000"
    ]
    for phone in phones:
        print(f"{phone}: {validate_phone(phone)}")

    print("date")
    dates = [
        "01.01.2023", "31.12.2023", "29.02.2024", "29.02.2023",
        "32.01.2023", "1.1.2023", "01-01-2023", "00.00.0000",
        "15.06.2025", "31.04.2023"
    ]
    for date in dates:
        print(f"{date}: {validate_date(date)}")

    print("username")
    usernames = [
        "user_1", "abcde", "a" * 20, "a" * 4, "1user",
        "user-name", "user name", "user_12345", "A_bC12", "admin_"
    ]
    for username in usernames:
        print(f"{username}: {validate_username(username)}")

    print("ip")
    ips = [
        "192.168.1.1", "0.0.0.0", "255.255.255.255", "256.1.1.1",
        "192.168.1", "192.168.1.1.1", "01.02.03.04", "10.0.0.1",
        "999.999.999.999", "1.1.1.1"
    ]
    for ip in ips:
        print(f"{ip}: {validate_ip(ip)}")