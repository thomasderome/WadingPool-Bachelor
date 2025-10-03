def add_11_to_21_end(list_in: list):
    for i in range(11, 22): 
        list_in.append(i)

    return list_in

print(add_11_to_21_end([1,2]))