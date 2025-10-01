string = "tutu on the tuki-kata"

def replace_word(string: str, str_replace: str, replace_by: str) -> str:
    return string.replace(str_replace, replace_by)

print(replace_word(string=string, str_replace="tu", repllace_by="ta"))