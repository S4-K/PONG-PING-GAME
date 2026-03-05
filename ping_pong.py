from pygame import *

win_width = 700
win_height = 500
window = display.set_mode((win_width, win_height))
display.set_caption("PING PONGS")
background = transform.scale(image.load("ping_pong_field.png"), (700, 500))
font.init()
game_font = font.Font(None, 50)
player1_lose = game_font.render('Player 1 be so for real', True, (200, 0, 0))
player2_lose = game_font.render('Player 2 wow you suck that much?', True, (200, 0, 0))
speed_x = 3
speed_y = 3

clock = time.Clock()
FPS = 60

class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, size_x, size_y, player_speed):
        super().__init__()
        self.image = transform.scale(image.load(player_image), (size_x, size_y))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):
   # method for controlling the sprite with keyboard arrows
    def update_r(self):
        keys = key.get_pressed()
        if keys[K_UP] and self.rect.y > 5:
            self.rect.y -= self.speed
        if keys[K_DOWN] and self.rect.y < win_height - 80:
            self.rect.y += self.speed
    def update_l(self):
        keys = key.get_pressed()
        if keys[K_w] and self.rect.y > 5:
            self.rect.y -= self.speed
        if keys[K_s] and self.rect.y < win_height - 80:
            self.rect.y += self.speed

racket_r = Player("racket.png", 25, 200, 70, 150, 5)
racket_l = Player("racket.png", 600, 200, 70, 150, 5)
ball = GameSprite('ball.png', 100, 100, 40, 40, 5)

game = True
finish = False
while game:
    

    for e in event.get():
        if e.type == QUIT:
            game = False
        
    if finish != True:
        ball.rect.x += speed_x
        ball.rect.y += speed_y
        window.blit(background, (0, 0))
        ball.reset()
        racket_r.reset()
        racket_r.update_r()
        racket_l.reset()
        racket_l.update_l()

        if ball.rect.y > win_height - 50 or ball.rect.y < 0:
            speed_y *= -1

        if sprite.collide_rect(racket_l, ball) or sprite.collide_rect(racket_r, ball):
            speed_x *= -1

        if ball.rect.x < 0:
            finish = True
            window.blit(player1_lose, (150, 200))

        elif ball.rect.x > win_width - 50:
            finish = True
            window.blit(player2_lose, (150, 200))

        
        display.update()
        clock.tick(FPS)
