def print_2_to_4(list_in: list):
    temp = ""
    for index in range(1, 4):
        temp+=f"{str(list_in[index])} "

    print(temp)

print_2_to_4([1,2,5,[0],'0'])