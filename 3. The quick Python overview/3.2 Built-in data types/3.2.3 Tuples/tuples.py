# Tuples are similar to lists but are immutable.

# A one-element tuple needs a comma.
one_element = (1,)
print(one_element) # (1,)

all_types = (1, "two", 3, 4.0, ["a", "b"], (5, 6)) # Different types in one list
print(all_types) # (1, 'two', 3, 4.0, ['a', 'b'], (5, 6))

# A list can be converted to a tuple by using the built-in function tuple
list_numbers = [1, 2, 3, 4]
print(tuple(list_numbers)) # (1, 2, 3, 4)

# Conversely, a tuple can be converted to a list by using the built-in function list
tuple_numbers = (1, 2, 3, 4)
print(list(tuple_numbers)) # [1, 2, 3, 4]