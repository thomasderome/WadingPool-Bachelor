def extract_decimal(float: float) -> int:
    return int(str(float).split(".")[1])

print(extract_decimal(float(input('Your decimal numer: '))))