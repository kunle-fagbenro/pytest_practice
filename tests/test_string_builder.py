from lib.string_builder import *

"""
Initially the output is an empty string
"""
def test_when_the_output_is_an_empty_string():

    string_builder = StringBuilder()
    assert string_builder.output() == ""


"""
When we add a single string
The output is now that string
"""
def test_adding_a_single_string_outputs_that_string():

    string_builder = StringBuilder()
    string_builder.add("hello")
    assert string_builder.output() == "hello"

"""
When we add multiple strings
The output is now that string
"""
def test_adding_multiple_strings_outputs_those_strings():

    string_builder = StringBuilder()
    string_builder.add("hello")
    string_builder.add(" ")
    string_builder.add("Olakunle")
    assert string_builder.output() == "hello Olakunle"

"""
When we add a single string
The size reflects the size of the string
"""
def test_adding_a_single_string_sets_size_to_that_string_size():

    string_builder = StringBuilder()
    string_builder.add("hello")
    assert string_builder.size() == 5

"""
When we add multiple strings
The size is the sum of all strings
"""
def test_adding_multiple_strings_outputs_total_size():

    string_builder = StringBuilder()
    string_builder.add("hello")
    string_builder.add(" ")
    string_builder.add("Olakunle")
    assert string_builder.size() == 14