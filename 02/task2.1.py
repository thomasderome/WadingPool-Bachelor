def cal(num: int) -> int:
    result = 0
    for i in range(1,6):
        result += pow(num, i)

    return result

print(cal(1))