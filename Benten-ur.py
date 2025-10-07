import pygame
import math
import datetime

pygame.init()
screen = pygame.display.set_mode((640, 480))

center = (320, 240)   # centrum
radius = 200          # radius
num_triangles = 12    # antal trekanter / ur-positioner
circle_g=360            # En fuld cirkel = 360 grader
angle_field = circle_g / num_triangles # Hvor mange grader ét felt fylder (360/12 = 30 grader)
angle_minut= circle_g/ 60   # Hvor mange grader ét minut/sekund fylder (360/60 = 6 grader)


# Farver til de 12 trekanter: (0,0,0) = sort, (0,255,0) = grøn.
# Rækkefølgen i listen bestemmer hvilke felter der bliver grønne/sorte.
colors = [
    (0, 0, 0),    
    (0, 0, 0),     
    (0, 255, 0),     
    (0, 255, 0),   
    (0, 255, 0),   
    (0, 0, 0), 
    (0, 0, 0),   
    (0, 0, 0),  
    (0, 255, 0),   
    (0, 255, 0),   
    (0, 255, 0),       
    (0, 0, 0)  
]

running = True  # starter uret.
while running: #holder programmet kørende indtil det lukkes 
    screen.fill((255, 255, 255))  # baggrund

    # tegn 12 trekanter
    for i in range(num_triangles):
                # Beregn vinkel for start og slut af feltet
        angle1 = math.radians(i * angle_field) # Startvinkel
        angle2 = math.radians((i + 1) * angle_field)  # Slutvinkel

        # Beregn koordinater på kanten af cirklen ved disse vinkler
        x1 = center[0] + radius * math.cos(angle1) 
        y1 = center[1] + radius * math.sin(angle1)
        x2 = center[0] + radius * math.cos(angle2)
        y2 = center[1] + radius * math.sin(angle2)

        # Vælg farve fra listen (sort eller grøn)
        color = colors[i % len(colors)]
        # Tegn trekant mellem centrum og de to punkter på kanten
        pygame.draw.polygon(screen, color, [center, (x1, y1), (x2, y2)])

    # tegn 12 urstreger
    for i in range(num_triangles):
        angle = math.radians(i * angle_field) # Beregn vinkel for denne streg

        #cos giver x retningen og sin giver y retningen
        inner_x = center[0] + (radius - 30) * math.cos(angle)  #styrer hvor langt inde i uret stregerne starter = 30 pixels
        inner_y = center[1] + (radius - 30) * math.sin(angle) #styrer hvor langt inde i uret stregerne starter = 30 pixels
        outer_x = center[0] + (radius ) * math.cos(angle) #styrer hvor langt ude stregerne slutter, de stopper ved yderste del af radius
        outer_y = center[1] + (radius ) * math.sin(angle) #styrer hvor langt ude stregerne slutter, de stopper ved yderste del af radius


        pygame.draw.line(screen, (128, 128, 128), (inner_x, inner_y), (outer_x, outer_y), 3)  #Tegner stregerne i grå


        pygame.draw.circle(screen, (128,128,128),center,radius +2,20) #kanten rundt om uret i grå
        pygame.draw.circle(screen, (211,211,211),center,20) #cirkel i midten af uret i lysere grå
        
    # Hent det aktuelle klokkeslæt
    now = datetime.datetime.now()
    hour = now.hour % 12 #bruges så uret kun har 12 timer og ikke 24 som på analogt 
    minute = now.minute # Henter minut
    second = now.second #Henter sekunder

    # Beregn vinkler i radianer
    hour_angle = math.radians((hour + minute/60) * angle_field - 90)  
    minute_angle = math.radians(minute * angle_minut - 90)
    second_angle = math.radians(second * angle_minut - 90)
# -90 flytter startpunktet fra kl. 3 (standard i cos/sin) til kl. 12, så uret vender rigtigt.

    # Beregn spidserne af viserne 
    hour_x = center[0] + (radius * 0.5) * math.cos(hour_angle)
    hour_y = center[1] + (radius * 0.5) * math.sin(hour_angle)

    minute_x = center[0] + (radius * 0.75) * math.cos(minute_angle)
    minute_y = center[1] + (radius * 0.75) * math.sin(minute_angle)

    second_x = center[0] + (radius * 0.8) * math.cos(second_angle)
    second_y = center[1] + (radius * 0.8) * math.sin(second_angle)
    
  # center[0] og center[1]  koordinaterne for midten af uret: 
  # center er (320, 240), så 320 er x-kordinaten og 240 er y-kordinateten
    
# O.5, 0.75 OG 0.8 bruges til at lave viserne mindre end radius. 
#cos og sin bruges til at lave en retning for viserne. retningen får man ved at gange cos og sin med længden ( radius * tallet).  
 # cos giver x retningen og sin giver y retningen og ved at gange med længden får man hvor langt viseren skal gå på akserne

    # Tegn visere
    pygame.draw.line(screen, (211,211,211), center, (hour_x, hour_y), 8)    # timeviser i lys grå
    pygame.draw.line(screen, (211,211,211), center, (minute_x, minute_y), 5) # minutviser i lys grå
    pygame.draw.line(screen, (211, 211, 211), center, (second_x, second_y), 2) # sekundviser i lys grå
    
    
    pygame.display.flip() #Gør så alt der er tegnet/kodet ovenover bliver vist på samme tid

    for event in pygame.event.get(): #Samler alt over, så programmet kan fungere 
        if event.type == pygame.QUIT: #Tjekker om brugeren har trylket på den røde knap = vinduet kan lukeks på den måde
            running = False #stopper og programmet lukker.

pygame.quit() # Lukker Pygame korrekt ned, når den er færdig. 

