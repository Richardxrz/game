import pygame
import sys

class Game:
    up_flag = False
    down_flag = False
    left_flag = False
    right_flag = False

    def __init__(self):
        pygame.init()

        self.screen = pygame.display.set_mode((1280,720))
        self.screen_rect = self.screen.get_rect()

        self.bg_color = (204,153,255)

        self.ship = pygame.image.load("images/player1.gif")
        self.ship_rect = self.ship.get_rect()
        self.ship_rect_x = self.ship_rect.x
        self.ship_rect_y = self.ship_rect.y
        self.ship_rect.midbottom = self.screen_rect.midbottom

        self.clock = pygame.time.Clock()

        pygame.display.set_caption("Alien invasion")

    def run_game(self):
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT or pygame.KEYDOWN:
                    sys.exit()
                    if event.key == pygame.K_ESCAPE:
                        sys.exit()
                if event.type == pygame.KEYDOWN:
                    if (event.key == pygame.K_UP or event.key == pygame.K_w
                        or event.key == pygame.K_W):
                        self.up_flag = True
                        if self.up_flag:
                            self.ship_rect_y += 3
                    elif (event.key == pygame.K_DOWN or event.key == pygame.K_s
                          or event.key == pygame.K_S):
                        self.down_flag = True
                        if self.down_flag:
                            self.ship_rect_y += 3
                    elif (event.key == pygame.K_LEFT or event.key == pygame.K_a
                          or event.key == pygame.K_A):
                        self.left_flag = True
                        if self.left_flag:
                            self.ship_rect_x -= 3
                    elif (event.key == pygame.K_RIGHT or event.key == pygame.K_d
                          or event.key == pygame.K_D):
                        self.right_flag = True
                        if self.right_flag:
                            self.ship_rect_x += 3

                # if event.type == pygame.KEYUP:
                #     if event.key == pygame.K_w:
                #         self.up_flag = False

            self.screen.blit(self.ship, self.ship_rect)
            self.screen.fill(self.bg_color)        
            pygame.display.flip()
            self.clock.tick(60)

if __name__ == '__main__':
    game = Game()
    game.run_game()