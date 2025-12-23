"""
PASSWORD STRENGTH CHECKER
-------------------------
Rules:
1. Minimum length: 8 characters
2. At least one uppercase letter
3. At least one lowercase letter
4. At least one digit
5. At least one special character

Concepts Used:
- Loops
- Conditions
- Built-in string methods
"""

def check_password_strength(password):
    # Rule flags
    has_upper = False
    has_lower = False
    has_digit = False
    has_special = False

    special_chars = "!@#$%^&*()-_=+[]{};:'\",.<>?/\\|"

    # Check each character in password
    for char in password:
        if char.isupper():
            has_upper = True
        elif char.islower():
            has_lower = True
        elif char.isdigit():
            has_digit = True
        elif char in special_chars:
            has_special = True

    # Strength evaluation
    if len(password) < 8:
        return "Weak: Password must be at least 8 characters long."

    if not has_upper:
        return "Weak: Add at least one uppercase letter."

    if not has_lower:
        return "Weak: Add at least one lowercase letter."

    if not has_digit:
        return "Weak: Add at least one digit."

    if not has_special:
        return "Weak: Add at least one special character."

    return "Strong Password ✔"


def main():
    print("===== PASSWORD STRENGTH CHECKER =====")
    password = input("Enter your password: ")

    result = check_password_strength(password)
    print(result)


main()
