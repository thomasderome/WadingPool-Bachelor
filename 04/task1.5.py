def int_analyse(num: int) -> str:
    response = ""
    if num == 42:
        response+="a"
    if num <= 21:
        response+="b"
    if num%2 == 0:
        response+="c"
    if num//2 < 21:
        response+="d"
    if num%2 != 0 or num >= 45:
        response+="e"
    if response == "":
        resp7+="f"

    return response

print(int_analyse(int(input("Enter you'r number: "))))