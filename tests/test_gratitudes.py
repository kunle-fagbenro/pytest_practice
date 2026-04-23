"""
from lib.most_often import *

def test_that_it_returns_the_number_that_appears_most_often():
    most = MostOften([1, 2, 1])
    assert most.get_most_often() == 1

def test_returns_no_clear_winner_when_two_items_the_same():
    most = MostOften([1, 2, 1, 2, 3])
    assert most.get_most_often() == "no clear winner"

def test_for_adding_a_new_number_stays_the_same():
    most = MostOften ([1, 2, 1, 4])
    assert most.get_most_often() == 1

def test_for_multiple_number_being_the_same():
    most = MostOften([1, 2, 3, 1, 2, 3])
    assert most.get_most_often() == "no clear winner"

def test_for_negative_number_in_list():
    most = MostOften([1, -2, 1])
    assert most.get_most_often() == 1

def test_for_single_items_showing_no_clear_winner():
    most = MostOften([1, 2, 3])
    assert most.get_most_often() == "no clear winner"
    """

