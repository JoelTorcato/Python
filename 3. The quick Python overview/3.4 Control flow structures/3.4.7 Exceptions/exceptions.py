class EmptyFileError (Exception): # Exception type defined from the base Exception type.
  pass 
files = ["file.txt"]
for file_name in files:
  try: # Block checked for IOError or EmptyFileError
    file = open(file_name, 'r')
    line = file.readline() # An IOError might occur.
    if line == "":
      file.close()
      raise EmptyFileError(f"{file_name}: is empty") # EmptyFileError raised.
  except IOError as error:
    print(f"{file_name}: could not be opened: {error.strerror}")
  except EmptyFileError as error:
    print(error)
  else: # An optional else clause is executed if no exception occurs.
    print(f"{file_name}: {line}")
  finally:
    print("Done processing", file_name) # An optional finally clause is always executed at the end of the block.