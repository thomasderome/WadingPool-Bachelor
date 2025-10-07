from english_words import english_words_set
from random import choice

class Hangman:
    def __init__(self, max_penality: int, file: str = None):
        self.alphabet = list("abcdefghijklmnopqrstuvwxyz")  
        self.penalty_counter = 0    
        self.letters_find = []
        self.letter_used = []

        self.max_penality = max_penality 

        self.setup_word(file=file)

    def setup_word(self, file = None):
        if file:
            with open(file, 'r') as f:
                word = f.read()
            print(word)
            word.split("\n")
            print(word)
            print(choice(word))
            print("")

        else: self.word_select = list(choice(list(english_words_set)).lower())
        
        for letter in self.word_select:
            if not letter in self.alphabet:
                self.letters_find.append(letter)

    def verif_win_loose(self) -> bool:
        if self.penalty_counter >= self.max_penality:
            return False
        else:
            verif = 0
            for letter in self.letters_find:
                verif += self.word_select.count(letter)
            if verif == len(self.word_select): 
                return True

    
    def write_word_and_pena(self):
        # Display the current state of the word and penalties
        temp = ""

        for letter_word in self.word_select:
            if letter_word in self.letters_find:
                temp+=f"{letter_word} "
            else:
                temp+="_ "

        return {"text": temp, "penalty": f"{self.penalty_counter}/{self.max_penality}", "letter_used": self.letter_used}

    def get_word_and_analyse(self, letter_or_word) -> bool | None:
        letter_select_or_word = letter_or_word
        if len(letter_select_or_word) == 1:
            # Single letter guess
            if letter_select_or_word in self.word_select and not letter_select_or_word in self.letters_find:
                self.letters_find.append(letter_select_or_word)
                return True

            else:
                if not letter_select_or_word in self.letter_used:
                    self.penalty_counter+=1
                    self.letter_used.append(letter_select_or_word)

        elif len(letter_select_or_word) == len(self.word_select):
            verif = 0

            for letter in set(list(letter_select_or_word)):
                verif += self.word_select.count(letter)

            if verif == len(self.word_select): 
                self.played = False
                self.win(letter_select_or_word)
                
            else:
                self.penalty_counter += 5

