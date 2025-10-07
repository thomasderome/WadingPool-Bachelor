from time import time
import pygame
import pygame_widgets
from pygame_widgets.button import Button
from Hangman import Hangman


class SingleScene:
    """A single-scene pygame launcher for the existing Hangman game.

    This file reorganizes the logic from `main.py` into a compact, single scene
    class that is easy to reuse or import from another script.
    """

    def __init__(self, max_time: int = 5, max_penalty: int = 12, file: str = None, size=(1280, 720)):
        # Reuse the project's Hangman class (note: Hangman.__init__ expects `max_penality`)
        self.core = Hangman(max_penality=max_penalty, file=file)

        pygame.init()
        pygame.font.init()
        self.screen = pygame.display.set_mode(size)
        self.clock = pygame.time.Clock()

        self.font = pygame.font.SysFont("Comic Sans MS", 64)
        self.small_font = pygame.font.SysFont("Comic Sans MS", 28)

        self.start_time = time()
        self.timer = {"min": 0, "s": 0}
        self.max_time = max_time

        self.loose_win = False
        self.show_message = ""

        self.buttons: list[Button] = []
        self._create_buttons()

    def _create_buttons(self):
        alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        x, y = 40, 350
        per_row = 13
        count = 0

        for letter in alphabet:
            btn = Button(
                win=self.screen,
                x=x,
                y=y,
                width=40,
                height=40,
                text=letter,
                onClick=lambda l=letter: self._on_click(l),
            )
            btn.letter = letter
            self.buttons.append(btn)

            count += 1
            if count % per_row == 0:
                y += 50
                x = 40
            else:
                x += 48

    def _on_click(self, letter: str):
        if self.loose_win:
            return

        response = self.core.get_word_and_analyse(letter.lower())
        for btn in self.buttons:
            if getattr(btn, "letter", None) == letter:
                if response:
                    btn.pressedColour = "green"
                else:
                    btn.pressedColour = "red"
                btn.disable()
                break

    def _draw_game(self):
        self.screen.fill((10, 10, 10))

        resp = self.core.write_word_and_pena()
        word_surf = self.font.render(resp["text"], False, (255, 255, 255))
        penalty_surf = self.small_font.render(resp["penalty"], False, (255, 255, 255))

        # timer
        self.timer["s"] = int(time() - self.start_time)
        if self.timer["s"] >= 60:
            self.start_time = time()
            self.timer["s"] = 0
            self.timer["min"] += 1

        timer_surf = self.small_font.render(
            f"{self.timer['min']}:{self.timer['s']:02d} / {self.max_time}:00",
            False,
            (255, 255, 255),
        )

        self.screen.blit(penalty_surf, (50, 20))
        self.screen.blit(word_surf, (50, 150))
        self.screen.blit(timer_surf, (900, 20))

    def _draw_end(self):
        self.screen.fill((0, 0, 0))
        lines = self.show_message.split("\n")
        y = 200
        for line in lines:
            surf = self.small_font.render(line, False, (255, 255, 255))
            self.screen.blit(surf, (100, y))
            y += 36

    def _check_end(self):
        response = self.core.verif_win_loose()
        if response is True:
            self.loose_win = True
            self.show_message = f"You win! {''.join(self.core.word_select)} - penalties: {self.core.penalty_counter}"
        elif response is False:
            self.loose_win = True
            self.show_message = f"You lose! max penalty exceeded. The word was: {''.join(self.core.word_select)}"
        elif self.timer["min"] >= self.max_time:
            self.loose_win = True
            self.show_message = f"You lose! time limit exceeded. The word was: {''.join(self.core.word_select)}"

    def start(self):
        running = True
        while running:
            events = pygame.event.get()
            for event in events:
                if event.type == pygame.QUIT:
                    running = False

            if not self.loose_win:
                self._draw_game()
                self._check_end()
            else:
                self._draw_end()

            pygame_widgets.update(events)
            pygame.display.flip()
            self.clock.tick(60)

        pygame.quit()


if __name__ == "__main__":
    # quick runner
    SingleScene(max_time=5, max_penalty=12, file=None).start()
