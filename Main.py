import pygame
import sys
from Enemy import Enemy
from Settings import *
from Player import Player

pygame.init()
pygame.mixer.init()

# SOUND 

bgm_sound = pygame.mixer.Sound("./hu-biip-mijun.wav")
death_sound = pygame.mixer.Sound("./sad-music-bgm-india-ver.wav")

bgm_sound.set_volume(0.9)

death_sound.set_volume(0.8)
# SCREEN 
screen = pygame.display.set_mode((LEBAR, TINGGI))
pygame.display.set_caption("Project UTS")
clock = pygame.time.Clock()

#  FONT 
font = pygame.font.SysFont("Poppins", 50)
small_font = pygame.font.SysFont("Poppins", 30)

#  OBJECT
player = Player(100, 300, 200, 200)

enemies = [
    Enemy(500, 300, 100, 100)
]

score = 0
game_state = "MENU"
running = True

#  BACKGROUND 
background = pygame.image.load("./assets/images/BACKGROUND.png")
background = pygame.transform.scale(background, (LEBAR, TINGGI))

# MENU
def draw_menu():
    screen.fill((10, 10, 10))

    title = font.render("Enemy Slayer", True, (255, 255, 255))
    play = small_font.render("1 - PLAY", True, (200, 200, 200))
    option = small_font.render("2 - OPTION", True, (200, 200, 200))
    exit = small_font.render("3 - EXIT", True, (200, 200, 200))

    screen.blit(title, (LEBAR//2 - 150, 150))
    screen.blit(play, (LEBAR//2 - 60, 260))
    screen.blit(option, (LEBAR//2 - 60, 300))
    screen.blit(exit, (LEBAR//2 - 60, 340))
# OPTION
def draw_option():
    screen.fill((15, 15, 15))

    title = font.render("OPTION", True, (255, 255, 255))

    text1 = small_font.render("A = Kiri", True, (200, 200, 200))
    text2 = small_font.render("D = Kanan", True, (200, 200, 200))
    text3 = small_font.render("J = Serang", True, (200, 200, 200))
    text4 = small_font.render("SHIFT = Dash", True, (200, 200, 200))
    text5 = small_font.render("ESC = Back", True, (255, 255, 0))

    screen.blit(title, (LEBAR//2 - 80, 120))
    screen.blit(text1, (LEBAR//2 - 120, 220))
    screen.blit(text2, (LEBAR//2 - 120, 260))
    screen.blit(text3, (LEBAR//2 - 120, 300))
    screen.blit(text4, (LEBAR//2 - 120, 340))
    screen.blit(text5, (LEBAR//2 - 120, 420))

#  HP BAR
def draw_hp(x, y, hp, max_hp):
    pygame.draw.rect(screen, (50, 50, 50), (x, y, 200, 20))
    fill = int((hp / max_hp) * 200)
    pygame.draw.rect(screen, (200, 0, 0), (x, y, fill, 20))
    pygame.draw.rect(screen, (255, 255, 255), (x, y, 200, 20), 2)
 
while running:
    clock.tick(fps)

    screen.fill((0, 0, 0))

    #  EVENTS
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # menuu
        if game_state == "MENU":
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_1:
                    game_state = "PLAY"
                    bgm_sound.play(-1)

                elif event.key == pygame.K_2:
                    game_state = "OPTION"

                elif event.key == pygame.K_3:
                    pygame.quit()
                    sys.exit()
        elif game_state == "OPTION":
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    game_state = "MENU"
        elif game_state == "PLAY":
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    player.jump()
                    player.attacking = True

                if event.key in [pygame.K_LSHIFT, pygame.K_RSHIFT]:
                    player.dash()

    # MENU 
    if game_state == "MENU":
        draw_menu()

    # option
    elif game_state == "OPTION":
        draw_option()

    #  game 
    elif game_state == "PLAY":

        screen.blit(background, (0, 0))

        pygame.draw.rect(screen, (100, 70, 30), (0, 400, LEBAR, 50))
        pygame.draw.line(screen, (150, 100, 50), (0, 450), (LEBAR, 450), 3)

        keys = pygame.key.get_pressed()
        player.move(keys)
        player.update()

        # cooldown hit
        if player.hit_cooldown > 0:
            player.hit_cooldown -= 1

        #  enemy 
        for enemy in enemies:
            enemy.update()

            # simple AI chase player
            if player.x < enemy.x:
                enemy.x -= 1
            else:
                enemy.x += 1

            enemy_body = pygame.Rect(
                enemy.x,
                enemy.y + 40,
                enemy.lebar,
                enemy.tinggi - 60
            )

            player_body = pygame.Rect(
                player.x,
                player.y,
                player.lebar,
                player.tinggi
            )

            # hit player
            if not enemy.dead and player_body.colliderect(enemy_body):
                if player.hit_cooldown == 0:
                    player.hp -= 1
                    player.hit_cooldown = 60
                    

            #  hit msu
            if player.attacking and not player.hit:
                if player.hitbox.colliderect(enemy_body):
                    enemy.hp -= 1
                    player.hit = True

                    if enemy.hp <= 0 and not enemy.dead:
                        enemy.dead = True
                        enemy.respawn_timer = 60
                        score += 10

            # RESPAWN 
            if enemy.dead:
                enemy.respawn_timer -= 1
                if enemy.respawn_timer <= 0:
                    enemy.respawn()

        # reset attack tiap frame
        player.attacking = False
        player.hit = False

        #  GAME OVER 
        if player.hp <= 0:
            bgm_sound.stop()
            death_sound.play()
            game_state = "GAME_OVER"

        # DRAW 
        draw_hp(20, 20, player.hp, player.max_hp)

        player.draw(screen)

        for enemy in enemies:
            if not enemy.dead:
                enemy.draw(screen)

        score_text = small_font.render(f"Score: {score}", True, (255, 255, 255))
        screen.blit(score_text, (20, 50))

    # GAME OVER 
    elif game_state == "GAME_OVER":
        screen.fill((0, 0, 0))

        text = font.render("GAME OVER", True, (255, 0, 0))
        score_text = small_font.render(f"Final Score: {score}", True, (255, 255, 0))
        retry = small_font.render("Press R to Restart", True, (255, 255, 255))

        screen.blit(text, (LEBAR//2 - 150, 200))
        screen.blit(retry, (LEBAR//2 - 150, 300))
        screen.blit(score_text, (LEBAR//2 - 120, 260))

        keys = pygame.key.get_pressed()
        if keys[pygame.K_r]:
            player.hp = player.max_hp
            player.x = 100
            player.y = 300
            score = 0
            game_state = "MENU"

    pygame.display.update()

pygame.quit()