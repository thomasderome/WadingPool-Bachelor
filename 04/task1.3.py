def odd_even(number: int) -> str:
    if number%2 == 0:
        return "This integer is even"
    
    else:
        return "This integer is odd"
    
print(odd_even(int(input('Enter your integer: '))))