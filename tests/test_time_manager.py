from lib.time_manager import *

"""
Given the text is empty
It returns empty string
"""
def test_text_is_empty():
    result = time_manager("")
    assert result == "The reading time to read this text is 0.0 minute(s)"


"""
Given the text is 200 words and does not contain punctuation
It returns the time to read the text
"""
def test_with_200_words_no_punctuations():
    result = time_manager("In a rapidly changing world the ability to learn and adapt has become one of the most valuable skills anyone can develop Technology continues to reshape industries creating new opportunities while making some traditional roles obsolete As a result individuals who commit to continuous learning are better positioned to navigate uncertainty and build meaningful careers This does not always require formal education self directed learning through online resources practical projects and collaboration can be just as effective Equally important is the ability to think critically and solve problems Information is abundant but understanding how to evaluate it and apply it in real situations is what sets people apart Strong communication skills also play a key role enabling individuals to share ideas clearly and work effectively within teams Ultimately growth is a combination of curiosity discipline and resilience Challenges are inevitable but they often provide the greatest opportunities for development By embracing a mindset focused on improvement and staying open to new ideas individuals can continue to evolve alongside the world around them and create lasting value in whatever path they choose")
    assert result == "The reading time to read this text is 0.905 minute(s)"


"""
Given the text is 200 words and does not contain punctuation
It returns the time to read the text
"""
def test_with_200_words_with_punctuations():
    result = time_manager("In a rapidly changing world, the ability to learn and adapt has become one of the most valuable skills anyone can develop. Technology continues to reshape industries, creating new opportunities while making some traditional roles obsolete. As a result, individuals who commit to continuous learning are better positioned to navigate uncertainty and build meaningful careers. This does not always require formal education; self-directed learning through online resources, practical projects, and collaboration can be just as effective. Equally important is the ability to think critically and solve problems. Information is abundant, but understanding how to evaluate it and apply it in real situations is what sets people apart. Strong communication skills also play a key role, enabling individuals to share ideas clearly and work effectively within teams. Ultimately, growth is a combination of curiosity, discipline, and resilience. Challenges are inevitable, but they often provide the greatest opportunities for development. By embracing a mindset focused on improvement and staying open to new ideas, individuals can continue to evolve alongside the world around them and create lasting value in whatever path they choose.")
    assert result == "The reading time to read this text is 0.9 minute(s)"