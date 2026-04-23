from lib.make_snippet import make_snippet

"""
Given string is less than 5 words
It returns string
"""
def test_given_string_less_than_5_words_return_string():
    result = make_snippet("My name is Ola")
    assert result == "My name is Ola"


"""
Given string is an empty string
It returns string
"""
def test_given_string_is_empty_return_string():
    result = make_snippet("")
    assert result == ""


"""
Given string is 5 words 
It returns string
"""
def test_given_string_is_5_words_return_string():
    result = make_snippet("My name is Ola Fagbenro")
    assert result == "My name is Ola Fagbenro"


"""
Given string is more than 5 words
It returns first five words and then '...'
"""

def test_given_string_more_than_5_words_return_string():
    result = make_snippet("My name is Ola Fagbenro and my wife's name is Betty")
    assert result == "My name is Ola Fagbenro..."


"""
Refractor this by defining the right terminology as 
text and not string for input also variable words_list
looks better with words
"""