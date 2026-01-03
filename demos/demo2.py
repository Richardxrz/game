import pygame
import sys

class Game:

    def __init__(self):
        """初始化游戏参数"""
        pygame.init()   # 初始化pygame
        # 创建游戏窗口
        self.screen = pygame.display.set_mode((800, 600))
        self.bg_color = (204, 153, 255)
        pygame.display.set_caption("Alien invasion")
        # 设置背景颜色
        self.screen.fill(self.bg_color)

    def run_game(self):
        """运行游戏主循环"""
        while True:
            # 监听事件
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    sys.exit()
                elif event.type == pygame.KEYDOWN:
                    # 按下ESC键退出
                    if event.key == pygame.K_ESCAPE:
                        sys.exit()

            # 刷新屏幕
            pygame.display.flip()

if __name__ == '__main__':
    ai = Game()
    ai.run_game()