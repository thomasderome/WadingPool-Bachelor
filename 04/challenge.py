def challenge(num_string: str) -> None:
    vowel = ['b', 'c', 'd', 'f', 'g', 'h', 'j', 'k', 'l', 'm', 'n', 'p', 'q', 'r', 's', 't', 'v', 'w', 'x', 'z']
    if num_string.find('0') != -1:
        return None
    elif num_string[-1:] in vowel:
        return num_string[:-1]
    elif int(num_string[:-1]) >= 42:
        return num_string[:-1]
    else:
        return num_string[-1:]
    
print(challenge(input('Enter one integer and string: ')))