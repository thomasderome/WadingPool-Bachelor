from pygame_widgets.button import Button
from Hangman import Hangman
import pygame_widgets
import pygame

class pygame_launch():
    def __init__(self):
        self.core_hangman = Hangman(12, 10)

        pygame.init()
        self.screen = pygame.display.set_mode((1280, 720))
        self.clock = pygame.time.Clock()

        pygame.font.init()
        self.font = pygame.font.SysFont('Comic Sans MS', 100)
        
        self.data = {}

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
                width=50,
                height=50,
                text=letter,
                onClick=lambda l=letter: self.click_button(l)
            )
            button_temp.letter = letter
            self.button.append(button_temp)

            count += 1
            if count == 3: 
                y+=60
                x=100
                count=0
            else: x += 60

    def write(self, loose_win: bool = False, text: str = None):
        if loose_win:
            self.screen.fill((0,0,0))

            temp_font = pygame.font.SysFont('Comic Sans MS', 50)
            temp = temp_font.render(text ,False ,"white" , None)

            self.screen.blit(temp, (300, 300))
        else:
            response=self.core_hangman.write_word_and_pena()
            self.data["word"] = self.font.render(response["text"], False, "white", None)
            self.data["penalty"] = self.font.render(response["penalty"], False, "white", None)

            self.screen.blit(self.data["penalty"], (1100, 50)) # Write penalty
            self.screen.blit(self.data["word"], (500,500)) # Write a word

    def update(self):
        self.gen_button()

        while self.running:
            events = pygame.event.get()
            for event in events:
                if event.type == pygame.QUIT:
                    pygame.quit()
                    run = False
                    quit()

            self.screen.fill("black")
            self.write()
            self.verif_win_loose()

            pygame_widgets.update(events=event)
            pygame.display.update()

            self.clock.tick(60)

        pygame.quit()

    def click_button(self, letter):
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
            self.write(loose_win=True, text=f"You'r win! {''.join(self.core_hangman.word_select)}: correct guess - {self.core_hangman.penalty_counter} penalties")
        elif response is False:
            self.write(loose_win=True, text=f"You'r loose ! The corrrect guess was: {''.join(self.core_hangman.word_select)}")

pygame_launch()
