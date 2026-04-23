# The below code is free coding without implementing TDD

"""
def fizzbuzz(num):
    if num % 3 == 0 and num % 5 == 0:
        return "Fizzbuzz"
    elif num % 3 == 0:
        return "Fizz"
    elif num % 5 == 0:
        return "Buzz"
    else:
        return num
    
print(fizzbuzz(1))
print(fizzbuzz(2))
print(fizzbuzz(3))
print(fizzbuzz(4))
print(fizzbuzz(5))
print(fizzbuzz(6))
print(fizzbuzz(7))
print(fizzbuzz(8))
print(fizzbuzz(9))
print(fizzbuzz(10))
print(fizzbuzz(11))
print(fizzbuzz(12))
print(fizzbuzz(13))
print(fizzbuzz(14))
print(fizzbuzz(15))
print(fizzbuzz(16))
print(fizzbuzz(17))
print(fizzbuzz(18))
print(fizzbuzz(19))
print(fizzbuzz(20))
"""

# Now we look at using TDD for the same task
# First, we give this a little scenerio to see how the code behaves


"""
Given a number not divisible by 3 or 5 (e.g. 1)
it return that number
"""

def fizzbuzz(num):
    if num % 15 == 0:
        return "Fizzbuzz"
    elif num % 3 == 0:
        return "Fizz"
    elif num % 5 == 0:
        return "Buzz"
    else:
        return num 