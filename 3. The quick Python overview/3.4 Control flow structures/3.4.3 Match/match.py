# point is an (first_point, second_point) tuple
point = (0, 1)

match point:
  case (0, 0):
    print("Origin")
  case (0, second_point):
    print(f"Second Point = {second_point}")
  case (first_point, 0):
    print(f"First Point = {first_point}")
  case (first_point, second_point):
    print(f"First Point = {first_point}, Second Point = {second_point}")
  case _:
    raise ValueError("Not a point")