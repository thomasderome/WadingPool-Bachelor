
def count(string: str, find: list) -> int:
    find_counter = 0 
    string_lower = string.lower() + string.lower()[::-1]
    
    for word_find in find:
        response = 0
        while response != -1:
            response = string_lower.find(word_find)
            if  response != -1:
                find_counter+=1
                string_lower = string_lower.replace(word_find, "", 1)

    return find_counter

print(count("the CataCat attaCk a Cat”", ['cat', 'garden', 'mice']))