"""
This program takes a string as an argument and returns 
the first five words and then a '...' (ellipsis)
"""

"""
code 1 works fine for empty, leass than or equal to five
returns string back

# code 1
def make_snippet(text):
    return text
"""

# code 2
def make_snippet(text):
    words = text.split()

    if len(words) > 5:
        return " ".join(words[:5]) + "..."
    else:
        return text