# age_checker Function Design Recipe

Copy this into a `recipe.md` in your project and fill it out.

## 1. Describe the Problem

_Put or write the user story here. Add any clarifying notes you might have._

As an admin
So that I can determine whether a user is old enough
I want to allow them to enter their date of birth as a string in the format `YYYY-MM-DD`.

As an admin
So that under-age users can be denied entry
I want to send a message to any user under the age of 16 saying their access is denied
And telling them their current age and the required age (16).

As an admin
So that old enough users can be granted access
I want to send a message to any user aged 16 or older to say that access has been granted.


## 2. Design the Function Signature

_Include the name of the function, its parameters, return value, and side effects._

```python
# EXAMPLE

def age_checker(dob):
    
    """
    Check age if old enough to be granted access or not.

    Parameters: (list all parameters and their types)
        dob = string in "YYYY-MM-DD" format for date of birth

    Returns: (state the return value and its type)
        a message (string) 

    Side effects: (state any side effects)
        This function doesn't print anything or have any other side-effects
    """
    pass # Test-driving means _not_ writing any code here yet.
```

## 3. Create Examples as Tests

_Make a list of examples of what the function will take and return._

```python
# EXAMPLE

"""
Given an empty string 
It returns a message to enter DOB in the right format "YYYY-MM-DD"
"""
age_checker("") => f"Please enter your Date of Birth (YYYY-MM-DD)"


"""
Given a string in the wrong format 
It returns a message to enter DOB in the right format "YYYY-MM-DD"
"""
age_checker("DD-MM-YYYY") => f"Please enter your Date of Birth (YYYY-MM-DD)"


"""
Given the right format and underage 
It returns a message that Access denied!. Current age and required age.
"""
age_checker("2011-06-23") => f"Access denied! You are 15 years old and the required age is 16"
"""


"""
Given the right format and old enough
It returns a message that Access granted!.
"""
age_checker("2000-03-07") => f"Access granted!"
"""


_Encode each example as a test. You can add to the above list as you go._

## 4. Implement the Behaviour

_After each test you write, follow the test-driving process of red, green, refactor to implement the behaviour._

Here's an example for you to start with:

```python
# EXAMPLE

from lib.extract_uppercase import *

"""
Given a lower and an uppercase word
It returns a list with the uppercase word
"""
def test_extract_uppercase_with_upper_then_lower():
    result = extract_uppercase("hello WORLD")
    assert result == ["WORLD"]
```

Ensure all test function names are unique, otherwise pytest will ignore them!