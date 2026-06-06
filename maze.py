from pygame import *


class GameSprite(sprite.Sprite):
    def __init__(self, p_image, p_x, p_y, p_speed):
        super().__init__()
        self.image = transform.scale(image.load(p_image), (65,65))
        self.speed = p_speed
        self.rect = self.image.get_rect()
        self.rect.x = p_x
        self.rect.y = p_y

    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):
    def update(self):
        keys = key.get_pressed()
        if keys[K_LEFT] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys[K_RIGHT] and self.rect.x < win_width - 80:
            self.rect.x += self.speed
        if keys[K_UP] and self.rect.y > 5:
            self.rect.y -= self.speed
        if keys[K_DOWN] and self.rect.y < win_height - 80:
            self.rect.y += self.speed

class Enemy(GameSprite):
    direction = "left"
    def update(self):
        if self.rect.x <= 470:
            self.direction = "right"
        if self.rect.x >= win_width - 85:
            self.direction = "left"
        
        if self.direction == "left":
            self.rect.x -= self.speed
        else:
            self.rect.x += self.speed

class Wall(sprite.Sprite):
    def __init__(self, c1, c2, c3, w_x, w_y, w_width, w_height):
        super().__init__()
        self.c1 = c1
        self.c2 = c2
        self.c3 = c3
        self.width = w_width
        self.height = w_height

        self.image = Surface([self.width, self.height])
        self.image.fill((c1, c2, c3))

        self.rect = self.image.get_rect()
        self.rect.x = w_x
        self.rect.y = w_y

    def draw_wall(self):
        draw.rect(window, (self.c1, self.c2, self.c3), (self.rect.x, self.rect.y, self.width, self.height))

win_width = 700
win_height = 500

window = display.set_mode((win_width,win_height))
display.set_caption('maze')
background = transform.scale(image.load('background.jpg'), (win_width, win_height))

w1 = Wall(132, 140, 117, 100, 20, 450, 10)
w2 = Wall(132, 140, 117, 100, 480, 350, 10)
w3 = Wall(132, 140, 117, 100, 20, 10, 380)
w4 = Wall(132, 140, 117, 200, 130, 10, 350)
w5 = Wall(132, 140, 117, 450, 130, 10, 360)
w6 = Wall(132, 140, 117, 300, 20, 10, 350)
w7 = Wall(132, 140, 117, 390, 120, 130, 10)

hero = Player('hero.png', 5, win_height - 80, 4)
cyborg = Enemy('cyborg.png', win_width - 80, 280, 4)
treasure = GameSprite('treasure.png', win_width - 120, win_height- 80, 4)

game = True
finish = False
clock = time.Clock()
FPS = 60

font.init()
font = font.Font(None, 70)

mixer.init()
mixer.music.load('musikk.ogg')
mixer.music.play()

win = font.render('Win', True, (255, 190, 0))
lose = font.render('Lose', True, (220, 0, 0))

money = mixer.Sound('money.ogg')
kick = mixer.Sound('kick.ogg')

while game:
    for e in event.get():
        if e.type == QUIT:
            game = False
    
    if finish != True:
        window.blit(background, (0,0))
        hero.update()
        cyborg.update()

        hero.reset()
        cyborg.reset()
        treasure.reset()

    w1.draw_wall()
    w2.draw_wall()
    w3.draw_wall()
    w4.draw_wall()
    w5.draw_wall()
    w6.draw_wall()
    w7.draw_wall()

    if sprite.collide_rect(hero, cyborg) or sprite.collide_rect(hero, w1) or sprite.collide_rect(hero, w2) or sprite.collide_rect(hero, w3) or sprite.collide_rect(hero, w4) or sprite.collide_rect(hero, w5) or sprite.collide_rect(hero, w6) or sprite.collide_rect(hero, w7):
        finish = True
        window.blit(lose, (200,200))
    if sprite.collide_rect(hero, treasure):
        finish = True
        window.blit(win, (200,200))
        money.play

    display.update()
    clock.tick(FPS)