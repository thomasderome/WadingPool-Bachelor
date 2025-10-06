from english_words import english_words_set
from random import choice
from time import time, sleep
from os import system, name

class Hangman:
    def __init__(self, max_penality: int, max_time: int):
        self.alphabet = list("abcdefghijklmnopqrstuvwxyz")  
        self.penalty_counter = 0    
        self.letters_find = []
        self.letter_used = []

        self.word_select = list(choice(list(english_words_set)).lower())
        self.max_penality = max_penality
        self.max_time = max_time * 60 

        self.setup_word()

    def setup_word(self):
        # Automatically reveal non-alphabetic characters (e.g., hyphens, spaces)
        for letter in self.word_select:
            if not letter in self.alphabet:
                self.letters_find.append(letter)

    def update(self):
        # Main game loop
        self.played = True
        self.write_word_and_pena()
        self.start_time = time()

        while self.played:
            self.get_word_and_analyse()
            self.clear()
            # Check for loss: too many penalties or time expired
            if self.penalty_counter >= self.max_penality or time()-self.start_time > self.max_time:
                self.played = False
                self.loose()

            elif self.played:
                # Check for win: all letters found
                verif = 0
                for letter in self.letters_find:
                    verif += self.word_select.count(letter)

                if verif == len(self.word_select): 
                    self.win(self.word_select)
                    break 

                self.write_word_and_pena()
    
    def write_word_and_pena(self):
        # Display the current state of the word and penalties
        temp = ""

        for letter_word in self.word_select:
            if letter_word in self.letters_find:
                temp+=letter_word
            else:
                temp+="_ "

        print(f"{temp}/ {self.penalty_counter} - {self.max_penality} penalty")
        print(f"Letter already tested: {', '.join(self.letter_used)}")
        print("")

    def get_word_and_analyse(self):
        letter_select_or_word = input("Enter the letter or full word: ")
        if len(letter_select_or_word) == 1:
            # Single letter guess
            if letter_select_or_word in self.word_select and not letter_select_or_word in self.letters_find:
                self.letters_find.append(letter_select_or_word)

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

    def win(self, guess):
        # Called when the player wins
        print(f"You'r win! {''.join(self.word_select)}: correct guess - {self.penalty_counter} penalties")

    def loose(self):
        # Called when the player loses
        print(f"You'r loose ! The corrrect guess was: {''.join(self.word_select)}")

    def clear(self):
        system("cls" if name == 'nt' else "clear")

hangman = Hangman(max_penality=12, max_time=10)
hangman.update()