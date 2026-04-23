from lib.check_codeword import *

"""
if the codeword is correct
Returns 'Correct! Come in.
"""

def test_with_correct_codeword():
    result = check_codeword("horse")
    assert result == "Correct! Come in."

"""
if the codeword has right first and last letters
Returns 'Close, but nope.'
"""   

def test_with_close_codeword():
    result = check_codeword("hope")
    assert result == "Close, but nope."

"""
if the codeword is wrong
Returns 'WRONG!'
"""

def test_with_incorrect_codeword():
    result = check_codeword("xmen")
    assert result == "WRONG!"

"""
if the codeword has the right first letter and the wrong last one
Returns 'WRONG!'
"""

def test_with_right_first_letter_and_wrong_last_letter():
    result = check_codeword("hat")
    assert result == "WRONG!"

"""
if the codeword has the wrong first letter and the right last one
Returns 'WRONG!'
"""

def test_with_wrong_first_letter_and_right_last_letter():
    result = check_codeword("mouse")
    assert result == "WRONG!"