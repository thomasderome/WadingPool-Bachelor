def integer_verifier(number: int) -> str:
    return "This is correct !" if number == 42 else "This isn't correct !"

print(integer_verifier(int(input("Enter you'r number: "))))