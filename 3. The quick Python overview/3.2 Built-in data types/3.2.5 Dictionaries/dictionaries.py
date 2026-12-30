numbers = {1: "one", 2: "two"}
print(numbers) # {1: 'one', 2: 'two'}

numbers["first"] = "one" # Sets the value of a new key, "first", to "one".
print(numbers) # {1: 'one', 2: 'two', 'first': 'one'}
print(len(numbers)) # 3

numbers[("Delorme", "Ryan", 1995)] = (1, 2, 3) # Keys can be numbers, string, tuples, or other immutable types.
print(list(numbers.keys())) # [1, 2, 'first', ('Delorme', 'Ryan', 1995)]
print(numbers) # {1: 'one', 2: 'two', 'first': 'one', ('Delorme', 'Ryan', 1995): (1, 2, 3)}
print(numbers[1]) # one
print(numbers.get("first", "not available")) # one

# get returns "not available" when a key isn't in a dictionary
print(numbers.get(3, "not available"))  # not available

# Keys must be of an immutable type, including numbers, strings, and tuples.
# Values can be any kind of object, including mutable types, such as lists and dictionaries.