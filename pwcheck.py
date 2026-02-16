# password checker for cs 3090 block project 2
# duncan gilbreath
# 2/16/2026
 
import re

# driver function for checking password, want to support these strategies: (common from what i have seen)
# must be at least 8 characters long
# must contain at least one uppercase letter
# must contain at least one lowercase letter
# must contain at least one number
# must contain at least one special character
# must not contain any whitespace
# must not contain any sequential characters
# must not contain any common passwords
def check_password(password):

    # passwords from https://nordpass.com/most-common-passwords-list/
    common_passwords = ["123456", "admin", "12345678", "123456789", "12345", "password", "1234567890"]

    score = 0
    feedback = []

    if len(password) < 8:
        feedback.append("Password must be at least 8 characters long")
        return "super weak", feedback
    elif len(password) < 12: 
        score += 1
    else: 
        score += 2
    
    #content checks
    #uppercase letter
    if not re.search(r'[A-Z]', password):
        feedback.append("Add an uppercase letter.")
    else: 
        score += 1

    #lowercase letter
    if not re.search(r'[a-z]', password):
        feedback.append("Add a lowercase letter.")
    else: 
        score += 1

    # number
    if not re.search(r'[0-9]', password):
        feedback.append("Add a number.")
    else: 
        score += 1

    # special character
    if not re.search(r'[!@#$%^&*()_+\-=\[\]{};\':"\\|,.<>\/?]', password):
        feedback.append("Add a special character.")
    else: 
        score += 1

    # pattern checks
    # no whitespace
    if re.search(r'\s', password):
        feedback.append("Remove whitespace.")
    else: 
        score -= 1

    # no sequential characters
    if re.search(r'(.)\1', password):
        feedback.append("Remove sequential characters.")
    else: 
        score -= 1

    # no common passwords
    if password in common_passwords:
        feedback.append("Choose a more unique password.")
    else: 
        score = 0
    
    # assign english to score
    if score <= 1: 
        strength = "super weak"
    elif score == 2:
        strength = "weak"
    elif score == 3:
        strength = "medium"
    elif score == 4:
        strength = "strong"
    else:
        strength = "very strong"
    return strength, feedback

def main():
    password = input("Enter a password: ")
    strength, feedback = check_password(password)
    print(f"Password strength: {strength}")
    print(f"Feedback: {feedback}")

if __name__ == "__main__":
    main()

