import math
import os
import random
from os import listdir
from os.path import isfile, join

import pygame
from pygame.constants import WINDOWCLOSE
from pygame.event import get

pygame.init()
pygame.display.set_caption("Platformer")

WIDTH, HEIGHT = 800, 600
FPS = 60
PLAYER_VEL = 5

window = pygame.display.set_mode((WIDTH, HEIGHT))


class Player(pygame.sprite.Sprite):
    COLOR = (255, 0, 0)

    def __init__(self, x, y, width, height):
        super().__init__()
        self.rect = pygame.Rect(x, y, width, height)
        self.x_vel = 0
        self.y_vel = 0
        self.mask = None
        self.direction = "right"
        self.animation_count = 0

    def move(self, dx, dy):
        self.x_vel += dx
        self.y_vel += dy

    def move_left(self, vel):
        self.x_vel = -vel
        if self.direction != "left":
            self.direction = "left"
            self.animation_count = 0

    def move_right(self, vel):
        self.x_vel = vel
        if self.direction != "right":
            self.direction = "right"
            self.animation_count = 0

    def loop(self, fps):
        self.move(self.x_vel, self.y_vel)
        ...


def get_background(name):
    image = pygame.image.load(join("assets", "backgrounds", name + ".png"))
    _, _, width, height = image.get_rect()
    tiles = []
    for i in range(WIDTH // width + 1):
        for j in range(HEIGHT // height + 1):
            pos = (i * width, j * height)
            tiles.append(pos)
    return tiles, image


def draw(window, background, bg_image):
    for tile in background:
        window.blit(bg_image, tile)
    pygame.display.update()


def main(window):
    clock = pygame.time.Clock()
    background, bg_image = get_background("yellow")

    running = True
    while running:
        clock.tick(FPS)
        draw(window, background, bg_image)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                break

    pygame.quit()
    quit()


if __name__ == "__main__":
    main(window)
