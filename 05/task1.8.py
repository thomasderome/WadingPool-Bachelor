def reverse_list(list_in: list):
    list_reverse=[]
    for element in range(len(list_in), 0, -1):
        list_reverse.append(element)

    return list_reverse

print(reverse_list([1, 2, 3, 4]))