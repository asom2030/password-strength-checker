print("=== Password Strength Checker ===")
print("Type 'exit' to close the program.")

while True:

    password = input("\nEnter a test password: ")

    if password.lower() == "exit":
        print("Thank you for using Password Strength Checker!")
        break

    score = 0
    recommendations = []

    common_patterns = [
        "12345", "password", "qwerty",
        "admin", "111111", "abc123", "welcome"
    ]

    if len(password) >= 12:
        score += 1
    else:
        recommendations.append("Use at least 12 characters.")

    if any(c.isupper() for c in password):
        score += 1
    else:
        recommendations.append("Add uppercase letters.")

    if any(c.islower() for c in password):
        score += 1
    else:
        recommendations.append("Add lowercase letters.")

    if any(c.isdigit() for c in password):
        score += 1
    else:
        recommendations.append("Add numbers.")

    if any(not c.isalnum() and not c.isspace() for c in password):
        score += 1
    else:
        recommendations.append("Add special characters.")

    if any(pattern in password.lower() for pattern in common_patterns):
        score = min(score, 2)
        recommendations.append("Avoid common words and patterns.")

    if len(password) < 8 or score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Medium"
    else:
        strength = "Strong"

    print("\nPassword Strength:", strength)
    print("Security Score:", score, "/ 5")

    print("\n=== Security Recommendations ===")

    if recommendations:
        for item in recommendations:
            print("-", item)
    else:
        print("All basic security checks passed.")

    print("--------------------------------")