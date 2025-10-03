def print_small_and_big(in_list: list):
    in_list.sort()
    return in_list[0], in_list[-1]
    
print(print_small_and_big([10, 15, 2, 50]))