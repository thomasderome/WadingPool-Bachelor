def frequency_word(file: str) -> dict:
    word_number = {}
    
    with open(file, 'r') as f:
        data = f.read().split()
    
    for word in data:
        word_number[word] = data.count(word)
        data.remove(word)


    total_word=sum(num_let for num_let in word_number.values())
    frequency = {}

    for num_letter in word_number.items():
        frequency[num_letter[0]] = num_letter[1]*100/total_word
    
    return frequency

print(frequency_word("zen.txt"))