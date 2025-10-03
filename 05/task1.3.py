def gen_list(lenght: int = 5):
    list = [0] * (lenght-2)
    list += [42]
    list += ["forty-two"]

    print(list)

gen_list()