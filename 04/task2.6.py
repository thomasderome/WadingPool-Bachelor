def jsp(num: int) -> None:
    for num_sel in range(2, num//2+1):
        response = ""
        for i in range(num, 0, -1):
            reslt = i*num_sel
            if reslt < num and num%2==0:
                response += f"{str(i*num_sel)} "

        print(response)

jsp(14)