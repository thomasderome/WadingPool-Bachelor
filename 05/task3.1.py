def jsp(in_list: list):
    if len(in_list) < len("welcome in"):
        return "welcome in"
    else:
        return "get lost!"

print(jsp(["You","Sam"]))