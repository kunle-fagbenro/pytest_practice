"""
This program takes the e in a string and puts it infront of the string it is in
"""

"""
first code for no e in string. works fine 
for an empty string too
# code 1
def e_extractor(str):
    return str
"""

"""
second code for an e in string
# code 2
def e_extractor(str):
    if "e" in str:
        index_of_e = str.index("e")
        letter_before_e = str[:index_of_e]
        letter_after_e = str[index_of_e + 1:] 
        return  f"e{letter_before_e}{letter_after_e}"  
   
    else:    
        return str
"""

"""
third code for multiple e's in string. This also works for 
multiple e's at the start of string
"""
"""
# code 3
def e_extractor(str):

    if "e" in str:
        letter_es = [letter for letter in str if letter == "e"]
        non_letter_es = [letter for letter in str if letter != "e"]
        letters = letter_es + non_letter_es
        return "".join(letters)
    else:
        return str
"""
    

"""
The fourth code below is the refractoring of the already working code above
to see if it could be made better
"""
# code 4
def e_extractor(str):
  
  if "e" in str:  
      new_str = ""
      for letter in str:
        if letter == "e":
            new_str = "e" + new_str
        else:
            new_str = new_str + letter
      return new_str

  else:
    return str