def first_function (x, y, z): # Functions are defined by using the def statement, parameters by position.
  value = x + 2 * y + z ** 2
  if value > 0:
    return x + 2*y + z**2 # The return statement evaluates the expression and returns its value.
  else:
    return 0

u, v = 3, 4
print(first_function(u, v, 2)) # 15

# Here, z and y are entered by name.
print(first_function(u, z = v, y = 2)) # 23

def second_function (x, y = 1, z = 1):
  return x + 2 * y + z ** 2

print(second_function(3, z = 4)) # 21

def third_function (x, y = 1, z = 1, *tup): # With a *, this collects all extra positional arguments into a tuple.
  print((x, y, z) + tup)

print(third_function(2)) # (2, 1, 1)