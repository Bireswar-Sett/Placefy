def validate_register(email, password):
    errors = []

    if not email or '@' not in email:
        errors.append("Invalid email")

    if not password or len(password) < 8:
        errors.append("Password must be at least 8 characters")

    return errors


def validate_login(email, password):
    errors = []

    if not email:
        errors.append("Email is required")

    if not password:
        errors.append("Password is required")

    return errors