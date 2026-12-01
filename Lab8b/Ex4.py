# Retrieving elements from a list
def get_element(list, index):
    if index < 0 or index >= len(list):
        return "Invalid index"
    return list[index]

my_list = [1, 2, 3, 4, 5]
print(get_element(my_list, 2))
print(get_element(my_list, 5))
