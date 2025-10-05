import pygame
import math
import datetime
import random

pygame.init()
screen = pygame.display.set_mode((1000, 800))
pygame.display.set_caption("Verdens fedeste ur!")

# funktion til at tegne hele mit ur.
def draw_clock():
    screen.fill((230, 153, 67))

    # ydre cirkel
    pygame.draw.circle(screen, (255, 255, 255), (500, 400), 300)
    pygame.draw.circle(screen, (0,0,0), (500, 400), 300, 5)
    
    # Loop til at lave streger til minutter
    for x in range (0, 360, 6):

        start_point = (500, 400)
        angle = x
        length = 300
        end_x = start_point[0] + length * math.cos(math.radians(angle))
        end_y = start_point[1] + length * math.sin(math.radians(angle))
        end_point = (end_x, end_y)

        pygame.draw.line(screen, (farve), start_point, end_point, 2)

        # indre cirkel til minut streger
        pygame.draw.circle(screen, (255, 255, 255), (500, 400), 250)

    # Loop til at lave streger til timer
    for x in range (0, 360, 30):

        start_point = (500, 400)
        angle = x
        length = 300
        end_x = start_point[0] + length * math.cos(math.radians(angle))
        end_y = start_point[1] + length * math.sin(math.radians(angle))
        end_point = (end_x, end_y)


        pygame.draw.line(screen, (farve[0]/2, farve[1]/2, farve[2]/2), start_point, end_point, 6)

        # indre cirkel for timestreger
        pygame.draw.circle(screen, (230, 153, 67), (500, 400), 230)

    # Indre cirkel og midtpunkt
    
    pygame.draw.circle(screen, (0,0,0), (500, 400), 5)

    # Henter tid
    now = datetime.datetime.now()
    hour = now.hour % 12 # % 12 for at få tiden ned i 12 timers format
    minute = now.minute
    second = now.second

    # Udregner vinkler til viserne / Der minuses med 90 for at den starter ved kl 12 og ikke kl 03 (enhedscirkel)
    hour_angle = (hour + minute / 60) * 30 - 90
    minute_angle = (minute + second / 60) * 6 - 90
    second_angle = second * 6 - 90


    # sekundviser
    second_length = 240
    second_x = 500 + second_length * math.cos(math.radians(second_angle))
    second_y = 400 + second_length * math.sin(math.radians(second_angle))
    pygame.draw.line(screen, (0,0,0), (500, 400), (second_x, second_y), 2)

    # minutviser
    minute_length = 220
    minute_x = 500 + minute_length * math.cos(math.radians(minute_angle))
    minute_y = 400 + minute_length * math.sin(math.radians(minute_angle))
    pygame.draw.line(screen, (0,0,0), (500, 400), (minute_x, minute_y), 5)

    # timeviser
    hour_length = 160
    hour_x = 500 + hour_length * math.cos(math.radians(hour_angle))
    hour_y = 400 + hour_length * math.sin(math.radians(hour_angle))
    pygame.draw.line(screen, (0,0,0), (500, 400), (hour_x, hour_y), 8)

clicks = []
def click_feature():
    #Her laver jeg nogle standard variabler som jeg bruger senere.
    font = pygame.font.Font('freesansbold.ttf', 32)
    X_text = 1000
    Y_text = 100
    text = font.render(f'Click count: {len(clicks)}', True, (100,100,100), (0,0,0))
    textRect = text.get_rect()
    textRect.center = (125, 125)
    screen.blit(text, textRect)
    #Mine If og Elif statements der afgør teksten alt efter antallet af clicks.
    if len(clicks) < 10:
        text1 = font.render('Prøv at klikke 10 gange.', True, (100,100,100), (0,0,0))
        textRect1 = text1.get_rect()
        textRect1.center = (X_text // 2, Y_text // 2)
        screen.blit(text1, textRect1)
    elif 25 > len(clicks) >= 10:
        text2 = font.render('Okay, spændende...prøv at klikke lidt mere.', True, (100,100,100), (0,0,0))
        textRect2 = text2.get_rect()
        textRect2.center = (X_text // 2, Y_text // 2)
        screen.blit(text2, textRect2)
    elif 50 > len(clicks) >= 25:
        text3 = font.render('Hmmmm, det var 25 gange. Prøv lidt mere.', True, (100,100,100), (0,0,0))
        textRect3 = text3.get_rect()
        textRect3.center = (X_text // 2, Y_text // 2)
        screen.blit(text3, textRect3)
    elif 100 > len(clicks) >= 50:
        text4 = font.render('Du mener det virkelig, måske der sker noget ved 100 gange.', True, (100,100,100), (0,0,0))
        textRect4 = text4.get_rect()
        textRect4.center = (X_text // 2, Y_text // 2)
        screen.blit(text4, textRect4)
    elif 10000 > len(clicks) >= 100:
        text5 = font.render('Tillykke, du gjorde det. Her er din præmie! En bamse :D', True, (100,100,100), (0,0,0))
        textRect5 = text5.get_rect()
        textRect5.center = (X_text // 2, Y_text // 2)
        screen.blit(text5, textRect5)
        pygame.draw.line(screen, (0,0,0), (570, 450), (640, 400), 5)
        pygame.draw.line(screen, (0,0,0), (430, 450), (360, 400), 5)
        pygame.draw.circle(screen, (79, 52, 24), (500, 500), 100)
        pygame.draw.circle(screen, (79, 52, 24), (500, 350), 75)
        pygame.draw.circle(screen, (0,0,0), (530, 325), 10)
        pygame.draw.circle(screen, (0,0,0), (470, 325), 10)
        pygame.draw.circle(screen, (79, 52, 24), (580, 310), 20)
        pygame.draw.circle(screen, (79, 52, 24), (420, 310), 20)
        pygame.draw.arc(screen, (0,0,0), (435, 310, 125, 75), 3.75, -0.5)
        pygame.draw.circle(screen, (0,0,0), (500, 530), 10)
        pygame.draw.circle(screen, (0,0,0), (500, 490), 10)
        pygame.draw.circle(screen, (0,0,0), (500, 570), 10)
        pygame.draw.circle(screen, (0,0,0), (500, 450), 10)         

last_second = -1
farve = (255, 255, 255)

#Loop der kører indtil man lukker programmet.
while True:
    #Denne del er sådan jeg kan ændre farve 1 gang i sekundet.
    now = datetime.datetime.now()
    if now.second != last_second:
        last_second = now.second
        farve = (random.randrange(255), random.randrange(255), random.randrange(255))

    # her caller jeg de to funktioner
    draw_clock()
    click_feature()
    #Denne del er sådan jeg kan lukke programmet. Det er også her jeg appender antal clicks.
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()
        elif event.type == pygame.MOUSEBUTTONDOWN:
            clicks.append(event.pos)
    #Til sidst opdaterer jeg det hele hver gang While True loopet kører.
    pygame.display.flip()