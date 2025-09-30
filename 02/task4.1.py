def cal_pi_deci(repetition: int, deci: int) -> float:
    posi=True
    result=0
    for i in range(1, repetition*2, 2):
        if posi: result+=1/i
        else: result-=1/i
        posi=not posi
        
    return round(result*4, deci)

print(cal_pi_deci(10000, 6))