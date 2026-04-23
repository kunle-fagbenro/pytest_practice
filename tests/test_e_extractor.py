from lib.e_extractor import e_extractor

"""
Given an empty string
It return an empty string
"""
def test_given_an_empty_str_return_empty_str():
    result = e_extractor("")
    assert result == ""


"""
Given a string without any e's in it
It returns the same string it was given
"""
def test_given_no_es_returns_same_string():
    result = e_extractor("wgsgdjkdygbfjvghncd")
    assert result == ("wgsgdjkdygbfjvghncd")


"""
Given a string without an e in it
It returns the string with that e relocated to the start
"""
def test_given_an_e_returns_string_with_e_at_start():
    result = e_extractor("hello")
    assert result == ("ehllo")


"""
Given a string without multiple e's in it
It returns the string with all e's relocated to the start
"""
def test_given_multiple_es_returns_string_with_es_at_start():
    result = e_extractor("heleleoe")
    assert result == ("eeeehllo")


"""
Given a string with e's already at the start
It returns the same string
"""
def test_given_multiple_es_at_start_returns_string():
    result = e_extractor("eeeehllo")
    assert result == ("eeeehllo")
    

"""
At this point, seems we have a working solution. Now let's 
refractor the code
"""
