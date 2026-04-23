from lib.includes_todo import includes_todo

"""
Given a text with an empty string
It returns a False
"""
def test_given_a_text_with_an_empty_string():
    result = includes_todo("")
    assert result == False


"""
Given a text with #TODO included at the front of the line
It returns a True
"""
def test_given_a_text_with_TODO_at_the_front_of_line():
    result = includes_todo("#TODO buy milk")
    assert result == True

"""
Given a text with #TODO included at the end of the line
It returns a True
"""
def test_given_a_text_with_TODO_at_the_end_of_line():
    result = includes_todo("Learn to test-drive my code #TODO")
    assert result == True

"""
Given a text that does not contain #TODO in the line
It returns a False
"""
def test_given_a_text_does_not_contain_TODO_in_the_line():
    result = includes_todo("Learn to test-drive my code tomorrow")
    assert result == False

"""
Given a text with #TODO included but in lowercase at in the line
It returns a True
"""
def test_given_a_text_with_TODO_in_lowercase_in_the_line():
    result = includes_todo("Learn to test-drive my code #todo")
    assert result == True