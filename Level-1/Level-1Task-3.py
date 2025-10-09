def validate_email(email):
    # Check if '@' exists and is not at the start or end
    if "@" not in email or email.startswith("@") or email.endswith("@"):
        return False
    
    # Split into username and domain
    parts = email.split("@")
    if len(parts) != 2:   # must have only one '@'
        return False
    
    username, domain = parts
    
    # Username should not be empty
    if not username:
        return False
    
    # Domain must contain a dot (.)
    if "." not in domain:
        return False
    
    # Domain name should not start or end with '.'
    if domain.startswith(".") or domain.endswith("."):
        return False
    
    return True


# Example usage
email = input("Enter an email address: ")
if validate_email(email):
    print("✅ Valid Email Address")
else:
    print("❌ Invalid Email Address")
