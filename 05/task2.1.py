def multi_element_of_list(in_list: list) -> int:
    multi = 1

    for element in in_list:
        multi *= element
    
    return multi

print(multi_element_of_list([5, 10, 500]))