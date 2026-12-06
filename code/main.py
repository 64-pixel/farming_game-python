
import pygame, sys
from settings import *
from level import Level
from main_menu import MainMenu


class Game:
    def __init__(self):
        pygame.init()

        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        self.clock = pygame.time.Clock()
        pygame.display.set_caption('Farm game')

        # Game state
        self.state = 'menu'
        self.level = None

        # Main menu
        self.main_menu = MainMenu(self.start_game, self.quit_game)

    def start_game(self):
        self.level = Level()
        self.state = 'game'

    def quit_game(self):
        pygame.quit()
        sys.exit()

    def run(self):
        while True:
            dt = self.clock.tick(60) / 1000

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.quit_game()

                if self.state == 'menu':
                    self.main_menu.handle_event(event)

            if self.state == 'menu':
                self.main_menu.update()

            elif self.state == 'game':
                self.level.run(dt)

            pygame.display.update()


if __name__ == '__main__':
    game = Game()
    game.run()
