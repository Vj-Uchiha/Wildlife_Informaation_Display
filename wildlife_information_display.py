
import pygame

pygame.init()

screen_width = 500
screen_height = 500

screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Tiger Wildlife Display")

background = pygame.transform.scale(
    pygame.image.load("background.png").convert(),
    (screen_width, screen_height)
)

tiger = pygame.transform.scale(
    pygame.image.load("tiger.png").convert_alpha(),
    (200, 200)
)

tiger_rect = tiger.get_rect(
    center=(screen_width // 2, screen_height // 2)
)

title_font = pygame.font.Font(None, 42)
info_font = pygame.font.Font(None, 28)

title = title_font.render(
    "Wildlife Spotlight: Tiger",
    True,
    pygame.Color("black")
)

title_rect = title.get_rect(center=(250, 45))

fact = info_font.render(
    "Tigers are powerful wild cats.",
    True,
    pygame.Color("black")
)

fact_rect = fact.get_rect(center=(250, 450))


def game_loop():
    clock = pygame.time.Clock()
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        screen.blit(background, (0, 0))
        screen.blit(tiger, tiger_rect)
        screen.blit(title, title_rect)
        screen.blit(fact, fact_rect)

        pygame.display.flip()

        clock.tick(30)

    pygame.quit()


if __name__ == "__main__":
    game_loop()
