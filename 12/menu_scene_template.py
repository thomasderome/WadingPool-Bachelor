"""Menu scene template for pygame projects.

This module provides a lightweight MenuScene class you can import and
customize. It follows the "scene" pattern: render, handle_input, start.

It is written to be compatible with `single_scene.py` above: the menu can
launch a `SingleScene` instance or any callable.
"""

import pygame
import pygame_widgets
from pygame_widgets.button import Button
from typing import Callable


class MenuScene:
    def __init__(self, title: str = "Menu", options: list[tuple[str, Callable]] = None, size=(800, 600)):
        pygame.init()
        pygame.font.init()
        self.screen = pygame.display.set_mode(size)
        self.clock = pygame.time.Clock()
        self.title = title
        self.font = pygame.font.SysFont("Arial", 40)
        self.small_font = pygame.font.SysFont("Arial", 20)

        # options is a list of tuples (label, callback)
        self.options = options or []
        self.buttons: list[Button] = []
        self._create_buttons()

        self.running = False

    def _create_buttons(self):
        # create buttons vertically centered
        x = 200
        y = 150
        width = 400
        height = 50
        gap = 16

        for label, callback in self.options:
            btn = Button(win=self.screen, x=x, y=y, width=width, height=height, text=label, onClick=callback)
            self.buttons.append(btn)
            y += height + gap

    def render(self):
        self.screen.fill((30, 30, 30))
        title_surf = self.font.render(self.title, False, (255, 255, 255))
        self.screen.blit(title_surf, (50, 40))

        for btn in self.buttons:
            # button rendering handled by pygame_widgets when update is called
            pass

    def handle_input(self, events):
        for event in events:
            if event.type == pygame.QUIT:
                self.running = False

    def start(self):
        self.running = True
        while self.running:
            events = pygame.event.get()
            self.handle_input(events)
            self.render()
            pygame_widgets.update(events)
            pygame.display.flip()
            self.clock.tick(60)


# Example usage (only runs when module executed directly):
if __name__ == "__main__":
    def dummy():
        print("Start game callback called")

    menu = MenuScene(title="Hangman Menu", options=[("Start Game", dummy), ("Quit", lambda: pygame.event.post(pygame.event.Event(pygame.QUIT)))])
    menu.start()
