import re

def is_valid_email(email):
    return bool(re.match(r"^[\w\.-]+@[\w\.-]+\.\w+$", email or ""))

def is_valid_phone(phone):
    return bool(re.match(r"^[6-9]\d{9}$", phone or ""))

def allowed_file(filename, allowed_ext):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in allowed_ext