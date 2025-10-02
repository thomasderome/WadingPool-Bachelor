def decrease_div_seven(min: int = 1, max: int = 10000) -> None:
    for i in range(max, min+1, -1):
        if i%7 == 0 and i%5 == 0:
            print(i)

decrease_div_seven()