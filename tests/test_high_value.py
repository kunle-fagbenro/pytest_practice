from lib.high_value import *

def test_init_1():
    mytest = HighValue(5,8)
    assert mytest.value_first == 5

def test_init_2():
    mytest = HighValue(5,8)
    assert mytest.value_second == 8

def test_get_highest_first():
    mytest = HighValue(8,5)
    assert mytest.get_highest() == "First value is higher"

def test_get_highest_second():
    mytest = HighValue(5,8)
    assert mytest.get_highest() == "Second value is higher"

def test_get_highest_equal():
    mytest = HighValue(5,5)
    assert mytest.get_highest() == "Values are equal"

def test_add_first():
    mytest = HighValue(5,8)
    # pass to the method
    mytest.add(5, 'first')
    # first should now == 10
    #test if first == 10
    assert mytest.value_first == 10

def test_add_second():
    mytest = HighValue(5,8)
    # pass to the method
    mytest.add(5, 'second')
    # first should now == 10
    #test if first == 10
    assert mytest.value_second == 13
# File: lib/high_value.py

""" class HighValue:
    # create an instance  create two values 1st and 2nd
    def __init__(self, value_first, value_second):
        self.value_first = value_first
        self.value_second = value_second

    # tests which of the two values are highest or if they are equal  returns string 
    def get_highest(self):
        if self.value_first > self.value_second:
            return "First value is higher"
        elif self.value_first < self.value_second:
            return "Second value is higher"
        else:
            return "Values are equal"
        
    # we pass a value to the method if first one increase that or if second increase second
    def add(self, increase_by, selection):
        if selection == "first":
            self.value_first += increase_by
        elif selection == "second":
            self.value_second += increase_by
"""