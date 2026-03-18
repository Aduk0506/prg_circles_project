password = input("Heslo:")

def analyze_password(password, min_length=8, require_digit=True):
    active_rules = require_digit + 1
    missing_rules = []
    if len(password) < min_length:
        missing_rules.append("min_length")


    for i in password:
        if i.isdigit():
            require_digit = True
        else:
            require_digit = False




    try:

        while min_length < 8:
            print("heslo je moc krátké")
            password = input("Heslo: ")
            continue

    return active_rules