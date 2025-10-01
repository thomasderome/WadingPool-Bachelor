string = input('Enter your string: ')

def gen_the_word(string: str) -> str:
    word_result = ""
    string_traitement = string.split()

    for word in string_traitement:
        word_result+= word[:1]

    return word_result

print(gen_the_word(string))