from lib.extract_uppercase_words import extract_uppercase_words

"""
Given an empty string
It returns an empty list
"""
def test_with_empty_string():
    result = extract_uppercase_words("")
    assert result == []


"""
Given a text with only lowercase words
It returns an empty list
"""
def test_with_only_lowercase_words():
    result = extract_uppercase_words("hello world i am a text")
    assert result == []


"""
Given a text with lowercase words and one uppercase
It returns a list with the uppercase word
"""
def test_with_lowercase_words_and_one_uppercase_word():
    result = extract_uppercase_words("hello WORLD")
    assert result == ["WORLD"]


"""
Given a text with mix of lowercase and uppercase words
It returns a list with the uppercase word
"""
def test_with_mixed_lowercase_and_uppercase_words():
    result = extract_uppercase_words("hello WORLD i AM a TEXT")
    assert result == ["WORLD", "AM", "TEXT"]


"""
Given a text with a mixed case word
It returns a list without the mixed case word
"""
def test_with_mixed_case_words_dont_count_as_uppercase():
    result = extract_uppercase_words("hello woRLD YES")
    assert result == ["YES"]


"""
Given a text with some punctuation in
It returns a list with uppercase words without the punctuation
"""
def test_with_some_punctuation_returns_uppercase_words():
    result = extract_uppercase_words("THIS: is COOL")
    assert result == ["THIS", "COOL"]