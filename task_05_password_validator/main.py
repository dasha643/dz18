import re


PASSWORD_PATTERN = re.compile(r'^(?=.*[A-Z])(?=.*[a-z])(?=.*\d)(?=.*[!@#$%^&*]).{8,64}$')


def validate_password(password: str) -> bool:
    """перевіряє вимоги до пароля"""
    return bool(PASSWORD_PATTERN.match(password))


if __name__ == '__main__':
    test_passwords = [
        "Password1!",
        "password1!",
        "PASSWORD1!",
        "Password!",
        "Password1",
        "Pw1!",
        "Passssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssworddddddd3!",
        "Valid_Pass123@",
        "Another$Secure9",
        "12345678!Aa",
    ]

    print("перевірка")
    for pasw in test_passwords:
        print(f"'{pasw}': {validate_password(pasw)}")