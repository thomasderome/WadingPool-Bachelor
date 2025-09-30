def decimal_reduce(number: float, deci: int) -> float:
    return float(str(number)[:len(str(number).split(".")[0])+deci+1]) 

def cal_pi(repetition: int, deci: int) -> float:
    calcul=[1]
    result_test = 0

    for i in range(3, repetition*2-2, 2):
        calcul.append(i**2)

    calcul.reverse()
    result_test=calcul[0]+6
    calcul.pop(0)

    for i in calcul:
        result_test=i/(result_test+6)

    return decimal_reduce(result_test + 3, deci)

print(cal_pi(10000, 6))