from lib.report_length import *

def test_length_of_string():
    result = report_length("oluwa jomi")
    assert result == "This string was 10 characters long."