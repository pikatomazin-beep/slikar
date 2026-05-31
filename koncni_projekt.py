import pygame

red = (255,0,0)
blue = (0,0,255)
green = (0,255,0)
black = (0,0,0)
white = (255,255,255)
color = (0,0,0)
pink = (255,51,255)
orange = (255,128,0)
yellow = (255,255,51)

v = 7
s = 7

kvadrat = pygame.Rect(0,0,20,20)
kvadrat1 = pygame.Rect(0,20,20,20)
kvadrat2 = pygame.Rect(0,40,20,20)
kvadrat3 = pygame.Rect(0,60,20,20)
kvadrat4 = pygame.Rect(0,450,20,20)
kvadrat5 = pygame.Rect(0,430,20,20)
kvadrat6 = pygame.Rect(0,80,20,20)
kvadrat7 = pygame.Rect(0,100,20,20)
kvadrat8 = pygame.Rect(0,120,20,20)
kvadratp = pygame.Rect(480,0,20,20)
kvadratm = pygame.Rect(480,20,20,20)

canvas = pygame.display.set_mode((500,500))

pygame.display.set_caption('Painter')

rism = False

ext= False
canvas.fill(white)
while not ext:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            ext = True

        if event.type == pygame.MOUSEBUTTONUP:
            rism = False
            pos = pygame.mouse.get_pos()
            if kvadrat.collidepoint(pos):
                color = black

            elif kvadrat1.collidepoint(pos):
                color = blue

            elif kvadrat2.collidepoint(pos):
                color = red

            elif kvadrat3.collidepoint(pos):
                color = green

            elif kvadrat6.collidepoint(pos):
                color = pink

            elif kvadrat7.collidepoint(pos):
                color = orange

            elif kvadrat8.collidepoint(pos):
                color = yellow

            elif kvadratp.collidepoint(pos):
                v += 2
                s += 2
            elif kvadratm.collidepoint(pos):
                v -= 2
                s -= 2
            elif kvadrat4.collidepoint(pos):
                canvas.fill(white)

            elif kvadrat5.collidepoint(pos):
                color = white

        if event.type == pygame.MOUSEBUTTONDOWN:
            rism = True
        if event.type == pygame.MOUSEMOTION:
            if rism == True:
                pos = pygame.mouse.get_pos()
                risbica = pygame.Rect(pos[0], pos[1], s, v)
                pygame.draw.rect(canvas, color, risbica)

    pygame.draw.rect(canvas, black, kvadrat)
    pygame.draw.rect(canvas, blue, kvadrat1)
    pygame.draw.rect(canvas, red, kvadrat2)
    pygame.draw.rect(canvas, green, kvadrat3)
    pygame.draw.rect(canvas, pink, kvadrat6)
    pygame.draw.rect(canvas, orange, kvadrat7)
    pygame.draw.rect(canvas, yellow, kvadrat8)
    pygame.draw.rect(canvas, green, kvadratp)
    pygame.draw.rect(canvas, red, kvadratm)
    pygame.draw.rect(canvas, (150,0,200), kvadrat4)
    pygame.draw.rect(canvas,(228,228,228), kvadrat5)
    pygame.display.update()