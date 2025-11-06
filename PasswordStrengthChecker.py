def check_password_strength(password):
    # Initialize criteria checks
    has_upper = False
    has_lower = False
    has_digit = False
    has_special = False
    special_characters = "!@#$%^&*()_+-=[]{}|;:,.<>?"

    # Check length
    if len(password) < 8:
        return "Weak: Password must be at least 8 characters."

    # Check each character
    for char in password:
        if char.isupper():
            has_upper = True
        elif char.islower():
            has_lower = True
        elif char.isdigit():
            has_digit = True
        elif char in special_characters:
            has_special = True

    # Calculate strength
    strength = 0
    if has_upper:
        strength += 1
    if has_lower:
        strength += 1
    if has_digit:
        strength += 1
    if has_special:
        strength += 1

    # Return result
    if strength == 4:
        return "Strong: Great password!"
    elif strength >= 2:
        return "Medium: Add more variety (uppercase, lowercase, digits, special chars)."
    else:
        return "Weak: Password needs more complexity."

# Test the function
print("Password Strength Checker\n")
password = input("Enter password to check: ")
result = check_password_strength(password)
print(result)
