def double_character(text: str) -> str:
    response = ""
    for letter in text:
        response+=letter*2

    return response

print(double_character(input("You'r text to double letter: ")))