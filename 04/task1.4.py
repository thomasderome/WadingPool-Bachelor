def access_code(password: str) -> str:
    if password == "open sesame":
        return "access granted"
    elif password == "will you open, you goddamn !@&/°":
        return "access fucking granted"
    else:
        return "permission denied"
    
print(access_code(input("Enter you'r passqord: ")))