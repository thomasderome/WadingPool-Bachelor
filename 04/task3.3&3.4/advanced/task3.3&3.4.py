from lib.class_detect_language import Language_detector as Ld
from threading import Thread

class Vigenere_cypher():
    def __init__(self):
        self.text_analyse = Ld()
        self.load_input_text()

        self.thread = []

    def load_input_text(self) -> None:
        with open('text_in.txt', 'r') as f:
            self.text = f.read()
            f.close()

    def vigenere_cypher_encryp(self, key: str, text: str) -> str:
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

    def vigenere_cypher_decrypt(self, key: str, text: str) -> str:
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

    def brute_force(self, length: int, text: str, start_gen_key: int = 0, end: int = 25) -> tuple:
        alphabet='abcdefghijklmnopqrstuvwxyz'
        n = len(alphabet)

        key = [start_gen_key]
        key += [0] * (length-1)

        best = ()   

        while sum(key) != end*length:
            for pos in range(length - 1, -1, -1):
                if key[pos] < n - 1:
                    key[pos] += 1
                    break
                key[pos] = 0

            key_gen = ""
            for num_letter in key:
                key_gen+=alphabet[num_letter]

            prediction = self.text_analyse.task_detector(self.vigenere_cypher_decrypt(key_gen, text)).get('English')

            if best == (): best = (prediction, key_gen)
            elif best[0] > prediction: best = (prediction, key_gen)

        self.result_thread(best)
        return None
    
    def multi_thread_brute_force(self, lenght_key: str, text: str, thread_number: int = 10) -> tuple:
        thread_cal = 25 // thread_number
        start_position = 0
        end_position = thread_cal
        
        for num in range(thread_number):
            print(start_position)
            print(end_position)
            Thread(target=self.brute_force, args=(lenght_key, text, start_position-1, end_position)).start()
            start_position+=thread_cal
            end_position+=thread_cal


    def result_thread(self, resposne: tuple):
        print(resposne)

test = Vigenere_cypher()
key = input('Key: ')
encrypt = test.vigenere_cypher_encryp(key, test.text)
brute_force = test.multi_thread_brute_force(lenght_key=len(key), text=encrypt, thread_number=2)

with open('out.txt', 'w') as f:
    f.write(encrypt)
    f.close()

