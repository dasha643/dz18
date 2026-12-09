import re


def clean_text(text: str) -> str:
    """видаляє зайві пробіли, повторювальні знаки оклику та порожні рядки"""
    cleaned = re.sub(r'[ \t]+', ' ', text)
    cleaned = re.sub(r'!+', '!', cleaned)
    lines = cleaned.split('\n')
    return '\n'.join(line for line in lines if line.strip())


def find_emails(text: str) -> list[str]:
    """знаходить всі адреси в тексті"""
    return re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', text)


def find_numbers(text: str)-> list[str]:
    """знаходить всі числа в тексті"""
    return re.findall(r'\b\d+\b', text)


def hide_emails(text: str)-> str:
    """замінює email на [EMAIL HIDDEN]"""
    return re.sub(
        r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}',
        '[EMAIL HIDDEN]',
        text,
    )


if __name__ == '__main__':
    text = """
    Hello       World!!!
    Python   is   awesome.
    Contact: test@gmail.com
    Another email: admin@example.com
    Price: 1000 UAH
    Discount: 25%
    """

    emails = find_emails(text)
    print(f"знайдені email {emails}")

    numbers = find_numbers(text)
    print(f"знайдені числа {numbers}")

    cleaned = clean_text(hide_emails(text))
    print("чистий текст")
    print(cleaned)