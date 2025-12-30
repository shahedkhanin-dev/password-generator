import secrets
import string

def generate_secure_password(length, use_upper, use_lower, use_digits, use_symbols):
    if length < 4:
        return "Error: Password length must be at least 4."

    char_pools = []
    password_chars = []

    if use_upper:
        char_pools.append(string.ascii_uppercase)
        password_chars.append(secrets.choice(string.ascii_uppercase))

    if use_lower:
        char_pools.append(string.ascii_lowercase)
        password_chars.append(secrets.choice(string.ascii_lowercase))

    if use_digits:
        char_pools.append(string.digits)
        password_chars.append(secrets.choice(string.digits))

    if use_symbols:
        char_pools.append(string.punctuation)
        password_chars.append(secrets.choice(string.punctuation))

    if not char_pools:
        return "Error: Select at least one character type."

    all_chars = ''.join(char_pools)

    while len(password_chars) < length:
        password_chars.append(secrets.choice(all_chars))

    secrets.SystemRandom().shuffle(password_chars)

    return ''.join(password_chars)


# ---------------- MAIN PROGRAM ----------------
print("===== Secure Password Generator =====")

try:
    length = int(input("Enter password length: "))

    use_upper = input("Include uppercase letters? (y/n): ").lower() == 'y'
    use_lower = input("Include lowercase letters? (y/n): ").lower() == 'y'
    use_digits = input("Include numbers? (y/n): ").lower() == 'y'
    use_symbols = input("Include symbols? (y/n): ").lower() == 'y'

    password = generate_secure_password(
        length, use_upper, use_lower, use_digits, use_symbols
    )

    print(f"\nGenerated Secure Password:\n{password}")

except ValueError:
    print("Error: Please enter a valid number for length.")