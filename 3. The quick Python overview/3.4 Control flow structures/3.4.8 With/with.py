filename = "file.txt"
with open(filename, "r") as file:
  for line in file:
    print(line)

# Equivalent
filename = "file.txt"
try: 
  file = open(filename, "r")
  for line in file:
    print(line)
except Exception as e:
  raise e
finally:
  file.close()