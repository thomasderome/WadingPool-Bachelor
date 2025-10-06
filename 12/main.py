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
        self.running = True
        self.font = pygame.font.Font(size=10)
        self.write()
        self.update()

    def gen_button(self):
        alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        self.button: Button = []

        x, y = 100,100
        count = 0
        for letter in alphabet:
            self.button.append(Button(
                win=self.screen,
                x=x,
                y=y,
                width=50,
                height=50,
                text=letter,
                onClick=lambda l=letter: self.click_button(l)
            ))

            count += 1
            if count == 3: 
                y+=60
                x=100
                count=0
            else: x += 60

    def write(self):
        self.font.render(self.core_hangman.write_word_and_pena()["text"], True, "white", "white")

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

            pygame_widgets.update(events=event)
            pygame.display.update()

            self.clock.tick(60)

        pygame.quit()

    def click_button(self, button):
        print(button)

pygame_launch()
#while running:
#    # poll for events
#    # pygame.QUIT event means the user clicked X to close your window
#    for event in pygame.event.get():
#        if event.type == pygame.QUIT:
#            running = False
#
#    # fill the screen with a color to wipe away anything from last frame
#    screen.fill("purple")
#
#    # RENDER YOUR GAME HERE
#
#    # flip() the display to put your work on screen
#    pygame.display.flip()
#
#    clock.tick(60)  # limits FPS to 60
#
#pygame.quit()