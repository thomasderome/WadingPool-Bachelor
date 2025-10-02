def cesar_encryp(key: int, text: str) -> str:
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    alphabet_cesar = alphabet[key:] + alphabet[:key]

    encrypt=""
    for letter in text:
        index = alphabet.find(letter)
        encrypt+=letter.replace(alphabet[index], alphabet_cesar[index])

    return encrypt

def decrypt_cesar(key: int, text: str) -> str:
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    key_t=26-key
    alphabet_cesar = alphabet[key_t:] + alphabet[:key_t]

    encrypt=""
    for letter in text:
        index = alphabet.find(letter)
        encrypt+=letter.replace(alphabet[index], alphabet_cesar[index])

    return encrypt

response=input('Decrypt = 0 or Encrypt = 1: ')
key=int(input('Key: '))
text=input('Text: ')
if response == '0':
    print(f"{text} with a key of {key} gives {decrypt_cesar(key,text)}")
elif response == "1":
    print(f"{text} with a key of {key} gives {cesar_encryp(key,text)}")