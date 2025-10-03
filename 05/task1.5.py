def remove_last(list_in: list) -> list:
    list_in.remove(list_in[-1])
    return list_in

print(remove_last([1, 2, 3]))