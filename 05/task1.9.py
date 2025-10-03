def print_one_by_two(list_in):
    for index in range(0, len(list_in)):
        if index % 2 == 0:
            print(list_in[index])

print_one_by_two([1, 2, 3, 4, 5])