
import sys
import random
import math
pygame.init()
WIDTH, HEIGHT = 900, 650
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()
BG = (50, 0, 70)
WHITE = (255, 255, 255)
start_time = pygame.time.get_ticks()
# stars
stars = [(random.randint(0, WIDTH), random.randint(0, HEIGHT)) for _ in range(120)]
# Balloons
class Balloon:
def __init__(self):
self.x = random.randint(50, WIDTH - 50)
self.y = HEIGHT + random.randint(50, 200)
self.color = random.choice([
(255, 0, 0), (255, 255, 0), (180, 0, 255), (0, 150, 255)
])
self.speed = random.uniform(1, 2)
def move(self):
self.y -= self.speed
def draw(self):
pygame.draw.ellipse(screen, self.color, (self.x, self.y, 22, 30))
pygame.draw.line(screen, WHITE, (self.x + 11, self.y + 30), (self.x + 11, self.y + 55), 1)
balloons = []
# Cake (smaller + below)
def draw_cake(stage):
base_y = 500 # نازل تحت
#class1
if stage >= 1:
pygame.draw.rect(screen, (110, 60, 30), (290, base_y, 320, 70))
pygame.draw.rect(screen, (235, 235, 235), (290, base_y, 320, 12))
# class 2
if stage >= 2:
pygame.draw.rect(screen, (130, 75, 40), (320, base_y - 60, 260, 60))
pygame.draw.rect(screen, (245, 245, 245), (320, base_y - 60, 260, 10))
# class 3
if stage >= 3:
pygame.draw.rect(screen, (150, 90, 50), (360, base_y - 120, 180, 60))
pygame.draw.rect(screen, (255, 255, 255), (360, base_y - 120, 180, 8))
# candle
def draw_candle():
pygame.draw.rect(screen, WHITE, (445, 330, 10, 50), border_radius=3)
def draw_flame(t):
flicker = math.sin(t * 10) * 3
x = 450 + flicker
pygame.draw.ellipse(screen, (100, 150, 255), (x - 4, 310, 8, 14))
pygame.draw.ellipse(screen, (255, 140, 0), (x - 3, 315, 6, 10))
