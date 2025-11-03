from settings import *
from button import Button

class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode(SCREEN_SIZE)
        pygame.display.set_caption("Fruit Ninja")

        self.clock = pygame.time.Clock()

        self.exit_button = Button(SCREEN_SIZE[0] - PADX - BUTTON_SIZE[0], PADY + 3 * (PADY + BUTTON_SIZE[1]), BUTTON_SIZE,
                                  "Exit", TEXT_SIZE,
                                  BUTTON_BG_COLOR, TEXT_COLOR)

    def run(self):
        while True:
            for event in pygame.event.get():
                if event == pygame.QUIT:
                    pygame.quit()
                    exit()
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if self.exit_button.hitbox.collidepoint(pygame.mouse.get_pos()):
                        return
            self.screen.fill((20, 20, 20))
            self.exit_button.draw(self.screen)
            pygame.display.flip()
            self.clock.tick(FPS)

