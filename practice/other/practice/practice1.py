# coding=gbk
import pygame
import sys

class Game:

    def __init__(self):
        """初始化游戏参数"""
        pygame.init()                                           #初始化pygame模块
        self.screen = pygame.display.set_mode((800, 600))       #设置窗口大小
        self.bg_color = (204, 153, 255)                         #设置背景颜色
        pygame.display.set_caption("Alien invasion")            #修改窗口名称
        self.screen.fill(self.bg_color)                         #填充窗口背景颜色
        

    def run_game(self):
        """游戏主循环"""
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:                   #点击窗口的退出按钮退出游戏
                    sys.exit()                                  
                elif event.type == pygame.KEYDOWN:              #检测事件——按下键盘
                    if event.key == pygame.K_ESCAPE:            #按下Esc键退出游戏
                        sys.exit()

            pygame.display.flip()                               #刷新窗口

if __name__ == '__main__':
    ai = Game()
    ai.run_game()

    #这样的注释方式不太好
    #python对空格敏感所以不建议给这么多空格