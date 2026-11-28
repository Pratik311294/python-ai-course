import secrets
import string

SYMBOLS = "!@#$%^&*"
def generate_password(length=12, use_symbols=True):
    characters = string.ascii_letters + string.digits
    if use_symbols:
        characters += SYMBOLS
    return "".join(secrets.choice(characters) for _ in range(length))

def passwordStrength(password):
    score =0
    if len(password) < 12:
        score+=1
    if any(c.lower() for c in password):
        score+=1
    if any(c.upper() for c in password):
        score+=1
    if any(c.isdigit() for c in password):
        score+=1
    if any(c in SYMBOLS for c in password):
        score+=1
    if score <=2:
     return "Weak password"
    if score==3:
        return "Moderate password"
    if score>=4:
        return "Strong password"

print(passwordStrength("Abcdefghij1!"))