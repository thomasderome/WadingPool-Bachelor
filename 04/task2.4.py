def jsp(min: int = -30, max: int = 30) -> None:
    for i in range(min, max+1):
        if i%5 == 0 and i%3 == 0:
            print("FizzBuzz")
        elif i%3 == 0:
            print("Fizz")
        elif i%5 == 0:
            print("Buzz")
        else:
            print(i)  

jsp()