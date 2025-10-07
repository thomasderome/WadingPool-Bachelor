from pygame_widgets.button import Button
from Hangman import Hangman
from time import time
import pygame_widgets
import pygame

class pygame_launch():
    def __init__(self, max_time: int = 5, max_penalty: int = 12, file: str = None,):
        self.core_hangman = Hangman(max_penality=max_penalty, file=file)

        pygame.init()
        self.screen = pygame.display.set_mode((1280, 720))
        self.clock = pygame.time.Clock()

        pygame.font.init()
        self.font = pygame.font.SysFont('Comic Sans MS', 100)
        
        self.data = {}

        self.start_time = time()
        self.timer = {"min": 0, "s":0}
        self.max_time = max_time 

        self.loose_win = False
        self.running = True
        self.update()

    def gen_button(self):
        alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        self.button: Button = []

        x, y = 100,100
        count = 0
        for letter in alphabet:
            button_temp = Button(
                win=self.screen,
                x=x,
                y=y,
                width=60,
                height=60,
                text=letter,
                onClick=lambda l=letter: self.click_button(l)
            )

            button_temp.letter = letter
            self.button.append(button_temp)

            count += 1
            if count == 3: 
                y+=70
                x=100
                count=0
            else: x += 70

    def write(self, loose_win: bool = False, text: str = None):
        self.screen.fill((0,0,0))

        if loose_win:
            temp_font = pygame.font.SysFont('Comic Sans MS', 50)

            align = 300
            if text.count('\n') != 0:
                for element in text.split('\n'):
                    self.screen.blit(temp_font.render(element ,False ,"white" , None), (400, align))
                    align+=30
    
            else: self.screen.blit(temp_font.render(text, False, "white", None), (400, align))

            self.loose_win = True

        else:
            response=self.core_hangman.write_word_and_pena()

            self.data["word"] = self.font.render(response["text"], False, "white", None)
            self.data["penalty"] = self.font.render(response["penalty"], False, "white", None)

            self.timer['s'] = int(time()-self.start_time)
            if self.timer["s"] == 60:
                self.start_time = time()
                self.timer["s"] = 0
                self.timer["min"] += 1

            self.data["timer"] = self.font.render(
                f"{':'.join(str(element) for element in self.timer.values())} / {self.max_time}:00", 
                False, "white", None)
                
            self.screen.blit(self.data["penalty"], (1100, 50)) # Write penalty
            self.screen.blit(self.data["word"], (500,500)) # Write a word
            self.screen.blit(self.data["timer"], (500, 50))

    def update(self):
        self.gen_button()

        while self.running:
            events = pygame.event.get()
            for event in events:
                if event.type == pygame.QUIT:
                    pygame.quit()
                    run = False
                    quit()

            if not self.loose_win:
                self.screen.fill("black")
                self.write() 
                self.verif_win_loose()

            pygame_widgets.update(events)
            pygame.display.update()

            self.clock.tick(60)

        pygame.quit()

    def click_button(self, letter):
        if not self.loose_win:
            response = self.core_hangman.get_word_and_analyse(letter.lower())
            for button in self.button: 
                if button.letter == letter:
                    if response: button.pressedColour = "green"
                    else: button.pressedColour = "red"
                    button.disable()
                    break

            self.write()

    def verif_win_loose(self):
        response = self.core_hangman.verif_win_loose()
        if response:
            self.write(loose_win=True, text=f"You'r win! {''.join(self.core_hangman.word_select)}: correct guess - {self.core_hangman.penalty_counter} penalty")
        elif response is False:
            self.write(loose_win=True, text=f"You'r loose because the max penalty is exceed ! \nThe corrrect guess was: {''.join(self.core_hangman.word_select)}")
        elif self.timer["min"] == self.max_time:
            self.write(loose_win=True, text=f"You'r loose because time limit is exceed ! \nThe word was: {''.join(self.core_hangman.word_select)}")

#penalty_max = int(input("Enter the max of penalty: "))
#max_time = int(input("Enter the time limit for game: "))
#custom_word = input("Custom word with file (.txt separate word by enter) = 1 or word random in english dictionnary = 2: ")
#
#if custom_word == "1": 
#    file = input("Enter the path of you'f folder: ")
#    print(exists(file))
#    if not exists(file):
#        print("This file not exist") 
#        file = None
#
#else: file = None
#
pygame_launch(max_penalty=12, max_time=5, file=None)

# MANQUE MENU POUR CONFIG LE JEUX, RECOMMENCER LA PARTIE
