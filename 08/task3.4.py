def celcius_to_fahrenheit(element: int):
    return element * (9/5) + 32

x = list(map(celcius_to_fahrenheit, [-10, 0, 17.6, 28, 100]))
print(x)