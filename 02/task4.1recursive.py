import sys
sys.setrecursionlimit(10000)

def cal_pi_recu(repetition: int = 10000, state: int = 1,deci: int = 6, result:float = 0, posi: bool = True):
    if not repetition == 0: return cal_pi_recu(repetition=repetition-2, state=state+2, deci=deci, result=result+(1/state if posi else -1/state), posi=not posi)
    else: return result * 4 

print(cal_pi_recu())