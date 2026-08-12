import pygame
import sys

pygame.init()
screen = pygame.display.set_mode((800,600))
pygame.display.set_caption("Menu test!")
clock = pygame.time.Clock()

running = True

def event_handler(game_state):
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse_pos = pygame.mouse.get_pos()
            if menu.button1.collidepoint(mouse_pos):
                gameOne()

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                game_state = False

    return game_state

def menu():
    running_menu = True

    while running_menu:
        screen.fill("purple")
        rect_info1 = pygame.Rect(30, 100, 100, 70)
        rect_info2 = pygame.Rect(30, 220, 100, 70)
        header_font = pygame.font.SysFont(None, 50)
        button_font = pygame.font.SysFont(None, 30)
        menu_title = header_font.render("MENU", True, "black")
        game1_btn_text = button_font.render("GAME 1", True, "black")
        game2_btn_text = button_font.render("GAME 2", True, "black")
        screen.blit(menu_title, (30, 30))

        menu.button1 = pygame.draw.rect(screen, "blue", rect_info1)
        menu.button2 = pygame.draw.rect(screen, "red", rect_info2)
        text_rect = game1_btn_text.get_rect(center=rect_info1.center)
        text2_rect = game1_btn_text.get_rect(center=rect_info2.center)
        screen.blit(game1_btn_text, text_rect)
        screen.blit(game2_btn_text, text2_rect)

        running_menu = event_handler(running_menu)
        pygame.display.flip()

def gameOne():
    running_game = True

    while running_game:
        screen.fill("green")
        font_obj = pygame.font.SysFont(None, 50)
        surprise_text = font_obj.render("SURPRISE", True, "white")
        screen.blit(surprise_text, (30, 100))

        running_game = event_handler(running_game)
        pygame.display.update()

while running:
    menu()
    pygame.display.update()
    clock.tick(60)