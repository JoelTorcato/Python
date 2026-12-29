all_types = [1, "two", 3, 4.0, ["a", "b"], (5, 6)] # A list its contains ints, float, string, list, and tuple.
print(all_types) # [1, 'two', 3, 4.0, ['a', 'b'], (5, 6)]

place = ["first", "second", "third", "fourth"]
print(place[0]) # first
print(place[2]) # third
print(place[-1]) # fourth
print(place[-2]) # third

# A slice [m:n], where m is the starting point and n is the exclusive ending point.
print(place[1:-1]) # ['second', 'third']
print(place[0:3]) # ['first', 'second', 'third']
print(place[-2:-1]) # ['third']
print(place[:3]) # ['first', 'second', 'third']
print(place[-2:]) # ['third', 'fourth']

# You can use this notation to add, remove, and replace elements in a list or to obtain an element or a new list that's a slice from it.
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9]
numbers[1] = "two"
numbers[8:9] = []
print(numbers) # [1, "two", 3, 4, 5, 6, 7, 8]

numbers[5:7] = [6.0, 6.5, 7.0] # The size of numbers increases by 1.
print(numbers) # [1, "two", 3, 4, 5, 6.0, 6.5, 7.0, 8]
print(numbers[5:]) # [6.0, 6.5, 7.0, 8]

values = [1, 2, 3, 4, 5, 6, 7, 8, 9]
print(len(values)) # 9

# The operators + and * each create a new list, leaving the original unchanged.
print([-1, 0] + values) # [-1, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

# values.method(arguments)
values.reverse()
print(values) # [9, 8, 7, 6, 5, 4, 3, 2, 1]