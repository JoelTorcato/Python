import math

# Division of integers with / results in a float,
# and division of integers with // results in truncation to an integer.

float_result = 5 / 2
print(float_result) # 2.5

forced_integer = 5 // 2
print(forced_integer) # 2

# ** (exponentiation)
exponentiation = 1000000001 ** 3 
print(exponentiation) # Integer size limited only by available memory.

# complex numbers
complex_numbers = (3+2j) * (4+9j)
print(complex_numbers) # (-6+35j)
print(complex_numbers.real) # -6.0
print(complex_numbers.imag) # 35.0

whole = round(3.49)
print(whole) # 3

# module.function(arguments)
math = math.ceil(3.49) # 4
print(math)

# Booleans
boolean = False
print(boolean) # False
print(not boolean) # True
