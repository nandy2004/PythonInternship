import string

def check_password_strength(password):
    # Criteria
    length = len(password) >= 8
    upper = any(ch.isupper() for ch in password)
    lower = any(ch.islower() for ch in password)
    digit = any(ch.isdigit() for ch in password)
    special = any(ch in string.punctuation for ch in password)
    
    # Strength evaluation
    score = sum([length, upper, lower, digit, special])
    
    if score == 5:
        return "Strong Password"
    elif score >= 3:
        return "Moderate Password"
    else:
        return "Weak Password"

# Example usage
pwd = input("Enter your password: ")
print(check_password_strength(pwd))
