# code 1
# def extract_uppercase_words(text):
#   return []


# code 2 (initial)
"""
def extract_uppercase_words(text):

    words = text.split(" ")
    uppercase_words = []

    for word in words:
        if word.isupper():
            uppercase_words.append(word)
    return uppercase_words
"""


# code 3 (same as code 2 but refractored)
"""
def extract_uppercase_words(text):

    words = text.split(" ")
    return [word for word in words if word.isupper()]
"""


# code 3 
"""
def extract_uppercase_words(text):

    words = text.split()
    uppercase_words = [word for word in words if word.isupper()]
    filtered_uppercase_words = []
    for word in uppercase_words:
        filtered_word = ""
        for letter in word:
            if letter.isalpha():
                filtered_word = filtered_word + letter
        filtered_uppercase_words.append(filtered_word)
    return filtered_uppercase_words
"""


# code 4 (Refractored, okay at this stage)
"""
def extract_uppercase_words(text):

    words = text.split()
    uppercase_words = [word for word in words if word.isupper()]
    filtered_uppercase_words = []
    for word in uppercase_words:
        filtered_letters = [letter for letter in word if letter.isalpha()]
        filtered_word = "".join(filtered_letters)
        filtered_uppercase_words.append(filtered_word)
    return filtered_uppercase_words
"""


# code 5 (Refractored, advanced level)
import re

def extract_uppercase_words(text):

    words = re.split(r"\W+", text)
    uppercase_words = [word for word in words if word.isupper()]
    return uppercase_words