def find_longest_word(file: str) -> str:
    with open(file, 'r') as f:
        data = f.read()
    
    return max(data.split(), key=len)

print(find_longest_word(file="./zen.txt"))