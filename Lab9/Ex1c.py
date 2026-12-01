# Open a file using "with"

with open("names.txt", "r") as file_object:
    contents = file_object.read()
    print(contents)
    contents_list = contents.splitlines()
    print (f"Number of names: {len(contents_list)}")
    for name in contents_list:
        print(name)