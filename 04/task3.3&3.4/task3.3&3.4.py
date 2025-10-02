from class_detect_language import Language_detector as find

def vigenere_cypher_encryp(key: str, text: str) -> str:
    alphabet = "abcdefghijklmnopqrstuvwxyz"

    encrypt=""
    index = 0
    for letter in text:
        test= alphabet.find(letter)

        if test != -1:
            encrypt+=alphabet[(test+alphabet.find(key[index]))%len(alphabet)]
            index+=1
            if index > len(key)-1: index = 0
        elif letter == " ":
            encrypt+=" "

    return encrypt

def vigenere_cypher_decrypt(key: str, text: str) -> str:
    alphabet = "abcdefghijklmnopqrstuvwxyz"

    encrypt=""
    index = 0
    for letter in text:
        test= alphabet.find(letter)

        if test != -1:
            encrypt+=alphabet[(test-alphabet.find(key[index]))%len(alphabet)]
            index+=1
            if index > len(key)-1: index = 0
        elif letter == " ":
            encrypt+=" "

    return encrypt

def brute_force(length: int, text: str):
    alphabet='abcdefghijklmnopqrstuvwxyz'
    n = len(alphabet)
    
    key = [0] * length
    
    best = ()
    text_analyse = find()    

    while sum(key) != 25*length:
        for pos in range(length - 1, -1, -1):
            if key[pos] < n - 1:
                key[pos] += 1
                break
            key[pos] = 0
        else:
            return  
        
        key_gen = ""
        for num_letter in key:
            key_gen+=alphabet[num_letter]

        prediction = text_analyse.task_detector(vigenere_cypher_decrypt(key_gen, text)).get('English')

        if best == ():
            best = (prediction, key_gen)
        elif best[0] > prediction:
            best = (prediction, key_gen)

    return best

text = """
I live in a busy city full of lights and noise.
Every morning, I wake up to the sound of traffic outside my window.
The streets are always crowded with people hurrying to work.
I like to walk to the nearby park to enjoy some quiet.
Skyscrapers rise high above the streets, reflecting the sunlight.
The smell of coffee from nearby cafes is everywhere.
Sometimes I take the subway to explore different neighborhoods.
Each area has its own unique shops and restaurants.
Street musicians play music on corners, creating a lively atmosphere.
I enjoy watching the sunset from the top of a tall building.
At night, the city lights sparkle like stars on the ground.
Restaurants are full of people sharing meals and conversations.
I often meet friends at a small coffee shop in the city center.
We talk about our day and plan for the weekend.
Sometimes, it is hard to find quiet in the city.
But the city also offers endless opportunities and excitement.
I love discovering new streets and hidden places.
The energy of the city is inspiring and motivating.
Even after a long day, I feel alive and connected.
City life can be exhausting, but it is always full of surprises.
"""

response=input('Decrypt = 0 or Encrypt = 1 or Brute focrce = 2: ')
key=input('Key: ')

if response == "0":
    vigenere_cypher_decrypt(key,text)
elif response == "1":
    vigenere_cypher_encryp(key, text)
elif response == "2":
    print(f"The potential key is: {brute_force(len(key), vigenere_cypher_encryp(key, text))[1]}")