my_list = [1, 3, 7, 15, 22, 34, 37, 43, 49, 57]
#      [0, 1, 2,  3,  4,  5,  6,  7,  8,  9]
def search(my_list, beggining, end, target):
    middle = round((end - beggining) / 2 + beggining)
    if my_list[middle] == target:
        return middle
    elif my_list[middle] > target:
        lower_middle = middle - 1
        return search(my_list, beggining, lower_middle, target)
    elif my_list[middle] < target:
        upper_middle = middle + 1
        return search(my_list, upper_middle, end, target)
print(search(my_list, 0, 9, 43))