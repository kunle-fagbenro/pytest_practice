# Now we look at using TDD for the same task
# First, we give this a little scenerio to see how the code behaves

from lib.fizzbuzz import fizzbuzz
"""
Given a number not divisible by 3 or 5 (e.g. 1)
it return that number
"""

def test_given_num_non_divisible_by_3_and_5_returns_number():
    result = fizzbuzz(1)
    assert result == 1

"""
Given a number divisible by 3 
it return 'Fizz'
"""

def test_given_num_divisible_by_3_returns_Fizz():
    result = fizzbuzz(12)
    assert result == "Fizz"

"""
Given a number divisible by 5 
it return 'Buzz'
"""

def test_given_num_divisible_by_5_returns_Buzz():
    result = fizzbuzz(10)
    assert result == "Buzz"

"""
Given a number divisible by 3 and 5 
it return 'Fizzbuzz'
"""

def test_given_num_divisible_by_3_and_5_returns_Fizzbuzz():
    result = fizzbuzz(15)
    assert result == "Fizzbuzz"