def delete_double(in_list: list) -> list:
    result = []

    for element in in_list:
        if not element in result:
            result.append(element)

    return result

print(delete_double([1, 1, 2, 2, 3]))
print(delete_double(["a", 2, "a", 2]))