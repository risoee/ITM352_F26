# Open a file using "with"

with open("name.txt", "r") as file_object:
    print(type(file_object))
    
print("File closed:", file_object.closed)