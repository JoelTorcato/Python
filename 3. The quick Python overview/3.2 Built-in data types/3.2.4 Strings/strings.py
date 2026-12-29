import re # Contains functions for working with strings

string = "live and  let \t  \tlive"
print(string.split())
print(string.replace(" let \t  \tlive", "enjoy life"))

without_spaces = re.compile(r"[\t ]+")
print(without_spaces.sub(" ", string))

number = 2.718
list_all_types = [1, "two", 3, 4.0,  ["a", "b"], (5, 6)]

# list is automatically converted to string by print()
print("The constant number is:", number,
      "and the list list_all_types is:", list_all_types) # The constant number is: 2.718 and the list list_all_types is: [1, 'two', 3, 4.0, ['a', 'b'], (5, 6)]
print(f"the value of numbers is: {number}") # the value of number is: 2.718