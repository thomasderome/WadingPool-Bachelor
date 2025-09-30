def num_digit(num: int) -> int:
    result=0
    for _ in str(num):
        result+=int(_)
    
    return result

print(num_digit(10*10))