# Includes #todo Function Design Recipe

Copy this into a `recipe.md` in your project and fill it out.

## 1. Describe the Problem

_Put or write the user story here. Add any clarifying notes you might have._

As a user
So that I can find my tasks among all my notes
I want to check if a line from my notes includes the string `#TODO`.


## 2. Design the Function Signature

_Include the name of the function, its parameters, return value, and side effects._

```python
# EXAMPLE

def extract_uppercase(mixed_words):
    """
    text = takes string as input
    return = output as Boolean (True or False)
    """
    pass # Test-driving means _not_ writing any code here yet.
```

## 3. Create Examples as Tests

_Make a list of examples of what the function will take and return._

```python
# EXAMPLE

"""
Given a text with an empty string
It returns a False
"""
includes_todo("") => boolean False


"""
Given a text with #TODO included at the front of the line
It returns a True
"""
includes_todo("#TODO buy milk") => boolean True

"""
Given a text with #TODO included at the end of the line
It returns a True
"""
includes_todo("Learn to test-drive my code #TODO") => boolean True

"""
Given a text that does not contain #TODO in the line
It returns a False
"""
includes_todo("Learn to test-drive my code tomorrow") => boolean False


_Encode each example as a test. You can add to the above list as you go._

## 4. Implement the Behaviour

_After each test you write, follow the test-driving process of red, green, refactor to implement the behaviour._

Here's an example for you to start with:

```python
# EXAMPLE

f
```

Ensure all test function names are unique, otherwise pytest will ignore them!
