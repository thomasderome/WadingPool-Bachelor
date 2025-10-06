def filter_list(in_list: list, min_len: int) -> list:
    for element in in_list:
        if not len(element) > min_len:
            in_list.remove(element)

    return in_list

print(filter_list(['apple', 'banana', 'kiwi', 'pear'], 4))