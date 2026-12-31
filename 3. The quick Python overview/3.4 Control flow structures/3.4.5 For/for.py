# The for loop is simples but powerful because it's possible to iterate over any iterable type, such as a list or tuple.

item_list = [3, "string1", 23, 14.0, "string2", 64]

for iteration in item_list: # iteration is assigned each value in the list.
  if not isinstance(iteration, int): # isinstance(object, classinfo)
    continue # If iteration isn't an integer, iteration is aborted by the continue.
  if not iteration % 7: # If iteration is divisible by 7, this will be 0 and therefore False.
    print(f"Found an integer divisible by seven: {iteration}")
    break # break ends the loop.

print("There are no numbers divisible by 7.")