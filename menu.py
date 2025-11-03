from settings import *
from button import Button
from game import Game

class Menu:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode(SCREEN_SIZE)
        pygame.display.set_caption("Fruit Ninja")

        self.game_button = Button(PADX, PADY, BUTTON_SIZE,
                                  "Play", TEXT_SIZE,
                                  BUTTON_BG_COLOR, TEXT_COLOR)

        self.bg_shop_button = Button(PADX, PADY + (PADY+BUTTON_SIZE[1]), BUTTON_SIZE,
                                  "Backgrounds", TEXT_SIZE,
                                  BUTTON_BG_COLOR, TEXT_COLOR)

        self.knife_shop_button = Button(PADX, PADY + 2*(PADY + BUTTON_SIZE[1]), BUTTON_SIZE,
                                     "Knives", TEXT_SIZE,
                                     BUTTON_BG_COLOR, TEXT_COLOR)

        self.exit_button = Button(PADX, PADY + 3*(PADY + BUTTON_SIZE[1]), BUTTON_SIZE,
                                     "Exit", TEXT_SIZE,
                                     BUTTON_BG_COLOR, TEXT_COLOR)

    def run(self):
        while True:
            for event in pygame.event.get():
                if event == pygame.QUIT:
                    pygame.quit()
                    exit()

                if event.type == pygame.MOUSEBUTTONDOWN:
                    if self.game_button.hitbox.collidepoint(pygame.mouse.get_pos()):
                        Game().run()
                    if self.bg_shop_button.hitbox.collidepoint(pygame.mouse.get_pos()):
                        print("backgrounds")
                    if self.knife_shop_button.hitbox.collidepoint(pygame.mouse.get_pos()):
                        print("knives")
                    if self.exit_button.hitbox.collidepoint(pygame.mouse.get_pos()):
                        pygame.quit()
                        exit()

            self.screen.fill((20, 20, 20))
            for button in [self.game_button, self.exit_button, self.bg_shop_button, self.knife_shop_button]:
                button.draw(self.screen)

            pygame.display.flip()
