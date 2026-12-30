# A set in Python is an unordered collection of objects, 
# used in situations where member-ship and uniqueness in the set are the main things you need to know about that object.

numbers = set([1, 2, 3, 1, 3, 5]) # Set created by using set() on a list.

# Duplicates are removed.
print(numbers) # {1, 2, 3, 5}

# Used to check for membership in a set.
print(1 in numbers) # True
print(4 in numbers) # 

# A frozenset is a set that is immutable.
numbers_frozenset = frozenset([1, 2, 3, 1, 3, 5])
print(numbers_frozenset) # frozenset({1, 2, 3, 5})