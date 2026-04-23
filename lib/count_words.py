"""
This count_words program takes a string as an argument 
and return the number of words in that string
"""

# code 1
# def count_words(text):
    # return 0

"""
# code 2
def count_words(text):
    words = text.split()

    if len(words) > 0:
        return len(words)
    else:
        return 0
"""
    

# code 3
def count_words(text):
    result = len(text.split())
    return result
