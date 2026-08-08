import re


def is_valid_email(email):

    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'

    return re.match(pattern, email)


# ================= LOGIN =================

def validate_login(email, password):

    if email.strip() == "":
        return False, "Please Enter Email."

    if password.strip() == "":
        return False, "Please Enter Password."

    if not is_valid_email(email):
        return False, "Invalid Email Address."

    return True, "Login Successful!"


# ================= REGISTER =================

def validate_register(name, email, phone, blood, password, confirm):

    if name.strip() == "":
        return False, "Please Enter Full Name."

    if email.strip() == "":
        return False, "Please Enter Email."

    if not is_valid_email(email):
        return False, "Invalid Email Address."

    if phone.strip() == "":
        return False, "Please Enter Phone Number."

    if not phone.isdigit():
        return False, "Phone Number Must Contain Only Digits."

    if len(phone) != 11:
        return False, "Phone Number Must Be 11 Digits."

    if blood == "Select Blood Group":
        return False, "Please Select Blood Group."

    if password == "":
        return False, "Please Enter Password."

    if len(password) < 6:
        return False, "Password Must Be At Least 6 Characters."

    if confirm == "":
        return False, "Please Confirm Password."

    if password != confirm:
        return False, "Passwords Do Not Match."

    return True, "Registration Successful!"