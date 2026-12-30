# The while loop is executed as long as the condition is True.

first_number, second_number, third_number, fourth_number = 0, 0, 100, 30

while third_number > fourth_number:
  first_number = first_number + fourth_number
  third_number = third_number - fourth_number
  if third_number < fourth_number + 2:
    second_number = second_number + third_number
    third_number = 0
  else:
    second_number = second_number + fourth_number + 2
    third_number = third_number - fourth_number - 2
  print (f"First Number = {first_number}, Second Number = {second_number}") # Prints values of first_number and second_numbers each time through the loop.
print(first_number, second_number)