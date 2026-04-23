from lib.count_words import count_words

"""
Given string is empty
It returns count is 0
"""

def test_given_empty_string_return_0():
    result = count_words("")
    assert result == 0

"""
Given string is more than a word
It returns number of words in the string
"""

def test_given_string_more_tha_a_word_return_num_of_words():
    result = count_words("My name is Ola Fagbenro")
    assert result == 5


"""
Refractoring could be not using the conditional statement 
and have some cleaner and shorter code
"""