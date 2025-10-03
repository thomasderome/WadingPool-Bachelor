def add_element_begin(list_in: list, element_add: any) -> list:
    list_in.insert(0, element_add)
    return list_in

print(add_element_begin([1, 2, 5], "you"))