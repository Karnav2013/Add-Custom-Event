import pygame
import random

pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))

clock = pygame.time.Clock()

WHITE = (255, 255, 255)

CHANGE_COLOR_EVENT = pygame.USEREVENT + 1
pygame.time.set_timer(CHANGE_COLOR_EVENT, 2000)  # Trigger every 2 seconds


class BoxSprite(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((100, 100))
        self.color = self.random_color()
        self.image.fill(self.color)
        self.rect = self.image.get_rect(center=(x, y))

    def random_color(self):
        return (
            random.randint(50, 255),
            random.randint(50, 255),
            random.randint(50, 255)
        )

    def change_color(self):
        self.color = self.random_color()
        self.image.fill(self.color)


sprite1 = BoxSprite(250, 300)
sprite2 = BoxSprite(550, 300)

all_sprites = pygame.sprite.Group()
all_sprites.add(sprite1, sprite2)

running = True
while running:
    clock.tick(60)
    screen.fill(WHITE)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == CHANGE_COLOR_EVENT:
            sprite1.change_color()
            sprite2.change_color()

    all_sprites.draw(screen)

    pygame.display.update()

pygame.quit()