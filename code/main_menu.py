import pygame
from settings import *


class MainMenu:


    def __init__(self, start_game, quit_game):
        self.start_game = start_game
        self.quit_game = quit_game
        self.display_surface = pygame.display.get_surface()

        self.title_font = pygame.font.Font('font/LycheeSoda.ttf', 70)
        self.font = pygame.font.Font('font/LycheeSoda.ttf', 36)
        self.small_font = pygame.font.Font('font/LycheeSoda.ttf', 26)

        self.buttons = ['Play', 'Settings', 'Quit']
        self.index = 1                      
        self.state = 'main'                 
        self.volume = 0.5

        self.btn_w, self.btn_h, self.gap = 300, 56, 18
        top = SCREEN_HEIGHT / 2 - 20
        self.rects = [
            pygame.Rect(SCREEN_WIDTH / 2 - self.btn_w / 2, top + i * (self.btn_h + self.gap),
                        self.btn_w, self.btn_h)
            for i in range(len(self.buttons))
        ]


        self.music_started = False
        try:
            pygame.mixer.music.load('audio/menu_music.wav')
            pygame.mixer.music.set_volume(self.volume)
        except pygame.error:
            print('Menu music not found: run generate_music.py first')


    def play_music(self):
        if not self.music_started:
            pygame.mixer.music.play(-1)    
            self.music_started = True

    def stop_music(self, fade_ms=600):
        pygame.mixer.music.fadeout(fade_ms)
        self.music_started = False


    def handle_event(self, event):
        if self.state == 'settings':
            if event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_ESCAPE, pygame.K_SPACE, pygame.K_RETURN):
                    self.state = 'main'
                elif event.key == pygame.K_LEFT:
                    self.set_volume(self.volume - 0.1)
                elif event.key == pygame.K_RIGHT:
                    self.set_volume(self.volume + 0.1)
            return

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                self.index = (self.index - 1) % len(self.buttons)
            elif event.key == pygame.K_DOWN:
                self.index = (self.index + 1) % len(self.buttons)
            elif event.key in (pygame.K_SPACE, pygame.K_RETURN):
                self.activate(self.index)

        elif event.type == pygame.MOUSEMOTION:
            for i, rect in enumerate(self.rects):
                if rect.collidepoint(event.pos):
                    self.index = i

        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            for i, rect in enumerate(self.rects):
                if rect.collidepoint(event.pos):
                    self.activate(i)

    def set_volume(self, value):
        self.volume = max(0.0, min(1.0, round(value, 1)))
        pygame.mixer.music.set_volume(self.volume)

    def activate(self, i):
        choice = self.buttons[i]
        if choice == 'Settings':
            self.state = 'settings'
        elif choice == 'Play':
            self.stop_music()
            self.start_game()
        elif choice == 'Quit':
            self.quit_game()


    def draw_main(self):
        title = self.title_font.render('Farming game', False, 'White')
        pos = title.get_rect(center=(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 4))
        self.display_surface.blit(title, pos)

        for i, (name, rect) in enumerate(zip(self.buttons, self.rects)):
            pygame.draw.rect(self.display_surface, 'White', rect, 0, 6)
            if i == self.index:
                pygame.draw.rect(self.display_surface, 'Black', rect, 4, 6)
            text = self.font.render(name, False, 'Black')
            self.display_surface.blit(text, text.get_rect(center=rect.center))

    def draw_settings(self):
        panel = pygame.Rect(0, 0, 460, 260)
        panel.center = (SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
        pygame.draw.rect(self.display_surface, 'White', panel, 0, 8)
        pygame.draw.rect(self.display_surface, 'Black', panel, 4, 8)

        head = self.font.render('Settings', False, 'Black')
        self.display_surface.blit(head, head.get_rect(midtop=(panel.centerx, panel.top + 20)))

        label = self.small_font.render(f'Music volume: {int(self.volume * 100)}%', False, 'Black')
        self.display_surface.blit(label, label.get_rect(center=(panel.centerx, panel.centery)))

        bar = pygame.Rect(0, 0, 300, 18)
        bar.center = (panel.centerx, panel.centery + 40)
        pygame.draw.rect(self.display_surface, (200, 200, 200), bar, 0, 4)
        fill = bar.copy(); fill.width = int(bar.width * self.volume)
        pygame.draw.rect(self.display_surface, 'Black', fill, 0, 4)

        hint = self.small_font.render('< > change   ESC back', False, (90, 90, 90))
        self.display_surface.blit(hint, hint.get_rect(midbottom=(panel.centerx, panel.bottom - 14)))

    def update(self):
        self.play_music()
        self.display_surface.fill((110, 170, 90))  
        if self.state == 'main':
            self.draw_main()
        else:
            self.draw_settings()