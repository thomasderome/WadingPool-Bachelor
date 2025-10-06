def counter_letter_in_text(text: str) -> dict:
    result = {}
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    for letter in text.lower():
        if letter in alphabet:
            result[letter] = result.get(letter, 0) + 1
    return result

def accunrancy_letter(count_letters: dict) -> dict:
    total_letter = sum(num_let for num_let in count_letters.values())
    accurancy = {}
    for num_letter in count_letters.items():
        accurancy[num_letter[0]] = num_letter[1]*100/total_letter
    return accurancy

with open('./zen.txt', 'r') as f:
    data = f.read()

print(accunrancy_letter(counter_letter_in_text(data)))