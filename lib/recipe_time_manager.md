# Time Manager Function Design Recipe

Copy this into a `recipe.md` in your project and fill it out.

## 1. Describe the Problem

_Put or write the user story here. Add any clarifying notes you might have._

> As a user
> So that I can manage my time
> I want to see an estimate of reading time for a text, 
> assuming that I can read 200 words a minute

## 2. Design the Function Signature

_Include the name of the function, its parameters, return value, and side effects._

```python
# EXAMPLE

def time_manager():
    """Estimates reading time from a text

    Parameters: (list all parameters and their types)
        text: a string containing words (e.g. "I have a baby ...")
        reading_time = a float & string containing estimated       reading time (e.g. 2.34 minutes)
        number_words = integer containing total words in a text

    Returns: (state the return value and its type)
        a string,with estimated reading time in float (e.g. "The reading time to read this text is 3.54 minutes.")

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
Given the text is empty
It returns empty string
"""
def time_manager(""): => [""]

"""
Given the text is 200 words and does not contain punctuation
It returns the time to read the text
"""
def time_manager("In a rapidly changing world the ability to learn and adapt has become one of the most valuable skills anyone can develop Technology continues to reshape industries creating new opportunities while making some traditional roles obsolete As a result individuals who commit to continuous learning are better positioned to navigate uncertainty and build meaningful careers This does not always require formal education self directed learning through online resources practical projects and collaboration can be just as effective

Equally important is the ability to think critically and solve problems Information is abundant but understanding how to evaluate it and apply it in real situations is what sets people apart Strong communication skills also play a key role enabling individuals to share ideas clearly and work effectively within teams

Ultimately growth is a combination of curiosity discipline and resilience Challenges are inevitable but they often provide the greatest opportunities for development By embracing a mindset focused on improvement and staying open to new ideas individuals can continue to evolve alongside the world around them and create lasting value in whatever path they choose"): => "The reading time to read this text is 1 minute(s)."


"""
Given the text is 200 words with punctuations
It returns the time to read the text
"""
def time_manager("In a rapidly changing world, the ability to learn and adapt has become one of the most valuable skills anyone can develop. Technology continues to reshape industries, creating new opportunities while making some traditional roles obsolete. As a result, individuals who commit to continuous learning are better positioned to navigate uncertainty and build meaningful careers. This does not always require formal education; self-directed learning through online resources, practical projects, and collaboration can be just as effective.

Equally important is the ability to think critically and solve problems. Information is abundant, but understanding how to evaluate it and apply it in real situations is what sets people apart. Strong communication skills also play a key role, enabling individuals to share ideas clearly and work effectively within teams.

Ultimately, growth is a combination of curiosity, discipline, and resilience. Challenges are inevitable, but they often provide the greatest opportunities for development. By embracing a mindset focused on improvement and staying open to new ideas, individuals can continue to evolve alongside the world around them and create lasting value in whatever path they choose."): => "The reading time to read this text is 1 minute(s)."


"""
Given the text is 350 words with punctuations
It returns the time to read the text
"""
def time_manager("In today’s fast-paced and ever-evolving world, the ability to learn continuously has become more important than ever before. Industries are being transformed by rapid technological advancements, and new tools are emerging that change the way people work, communicate, and solve problems. As a result, individuals who remain curious and committed to developing their skills are more likely to thrive in both their personal and professional lives.

Learning is no longer confined to traditional classrooms. With the rise of online platforms, open-source resources, and collaborative communities, anyone can access high-quality information and build practical skills from anywhere in the world. This shift has empowered people to take control of their own development, explore new interests, and even transition into entirely new careers. However, access to information alone is not enough. The ability to think critically, ask the right questions, and apply knowledge effectively is what truly drives success.

Another key factor in long-term growth is resilience. Challenges and setbacks are inevitable, especially when learning something new or stepping outside of one’s comfort zone. Instead of viewing these obstacles as failures, successful individuals see them as opportunities to improve and refine their approach. This mindset not only builds confidence but also strengthens problem-solving abilities over time.

Furthermore, strong communication and collaboration skills are essential in a connected world. Being able to express ideas clearly, listen actively, and work with others from diverse backgrounds enhances both individual and team performance. Ultimately, growth is a continuous journey that requires dedication, adaptability, and an openness to change. By embracing lifelong learning and maintaining a positive mindset, individuals can unlock their full potential and create meaningful impact in whatever path they choose."): => "The reading time to read this text is 1 minute(s)."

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