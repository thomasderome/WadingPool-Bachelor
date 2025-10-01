import json 

with open('dump_letter_frequency_language_wikipedia.json', 'r') as f:
    data = json.load(f)

language = data['headers']
language.remove('Letter')

letters = data['rows']

index = 1

result = {}
all_letters = []

for _ in language:
    all_letters=[]
    result[_] = {}
    for letter in letters:
        result[_].update({letter[0]: float(letter[index].replace('%', '').replace('~','').replace('(', '').replace(')', '').replace('*',''))})
        all_letters.append(letter[0])
    index+=1
    if index == 16:
        break

with open('letter_frequency_traite.json', 'w') as f:
    json.dump(result, f , indent=4)
    f.close()

with open('all_letters.json', 'w') as f:
    json.dump(all_letters, f, indent=4)
    f.close()