import pygame
from pygame import *
screen_width=600
screen_height=600
screen=pygame.display.set_mode((screen_width,screen_height))
pygame.display.set_caption("Colour Changing Sprite")
current_color="white"
square_width=60
square_height=60
run=True

squarex=100
squarey=100




while run:
    for i in pygame.event.get():
        if i.type == pygame.QUIT:
            pygame.quit()
            run=False
        key_pressed=pygame.key.get_pressed()
        if key_pressed [pygame.K_LEFT] :
            squarex=squarex-50

        if key_pressed [pygame.K_RIGHT] :
            squarex=squarex+50

        if key_pressed [pygame.K_UP] :
            squarey=squarey-50

        if key_pressed [pygame.K_DOWN] :
            squarey=squarey+50


        if squarex > 530:
            current_color=("red")

        elif squarex < 30 :
            current_color=("yellow")

        elif squarey > 530:
            current_color=("light blue")

        elif squarey < 30:
            current_color=("light green")

        else :
            current_color=("White")
    screen.fill("black")
    pygame.draw.rect(screen,current_color,(squarex,squarey,square_width,square_height))
    pygame.display.update()





