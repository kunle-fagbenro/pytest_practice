"""
Given an empty string 
It returns a message to enter DOB in the right format "YYYY-MM-DD"
"""
# code 1
"""
def age_checker(str):
    return "Please enter your Date of Birth (YYYY-MM-DD)"
"""

# code 2
from datetime import datetime # import datetime class. Helps work with current date and converts strings into dates

def age_checker(dob): # function age_checker and dob string input expected "YYYY-MM-DD"
    #  strptime converts string into a date format. The date() removes time and keeps just date. birth now proper date object
    try:
        birth = datetime.strptime(dob, "%Y-%m-%d").date()
    except:
        return "" # handling wrong format, more like an error message

    today = datetime.today().date() # gets today's date (current date from the system)

    age = today.year - birth.year - ( # basic age e.g. 2026 -2000 = 26
        (today.month, today.day) < (birth.month, birth.day) # Adjustment, if birthday has happened or not
    ) # if birthday passed, minus 0 if not yet minus 1

    if age >= 16:
        return f"Access granted! You are {age} years old"
    else:
        return f"Access denied! You are {age} years old and the required age is 16"