from lib.age_checker import age_checker

"""
Given an empty string 
It returns a message to enter DOB in the right format "YYYY-MM-DD"
"""
def test_with_empty_string(): 
    result = age_checker("")
    assert result == ""


"""
Given a string in the wrong format 
It returns a message to enter DOB in the right format "YYYY-MM-DD"
"""
def test_with_string_in_wrong_format():
    result = age_checker("17-11-2003")
    assert result == ""


"""
Given the right format and underage 
It returns a message that Access denied!. Current age and required age.
"""
def test_string_in_right_format_but_underage(): 
    result = age_checker("2012-10-21")
    assert result == "Access denied! You are 13 years old and the required age is 16"


"""
Given the right format and old enough 
It returns a message that Access denied!. Current age and required age.
"""
def test_string_in_right_format_and_old_enough(): 
    result = age_checker("2000-03-07")
    assert result == "Access granted! You are 26 years old"