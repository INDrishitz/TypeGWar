import sys
import pygame
from pygame.locals import *
def main():
    pygame.init()
    screen = pygame.display.set_mode((1280,720))
    pygame.display.set_caption("TypeGWar")
    #pygame.display.toggle_fullscreen()
    clock =pygame.time.Clock()
    baseFont=pygame.font.Font(None,32)
    userText=''
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.type == pygame.K_BACKSPACE:
                    userText = userText[:-1]
                else:
                    userText+=event.unicode
        screen.fill("black")
        textSurface=baseFont.render(userText,True,(255,255,255))
        screen.blit(textSurface,(2,2))

        # game here

        pygame.display.flip()
        clock.tick(60)


if __name__ == '__main__': main()
