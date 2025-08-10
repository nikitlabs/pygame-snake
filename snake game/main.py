import pygame
import sys
from pygame.math import Vector2
import random

class Snake:
    def __init__(self):
        self.body = [Vector2(5,10),Vector2(4,10),Vector2(3,10)]
        self.direction = Vector2(1,0)
        self.new_block = False
        self.tail_up = pygame.image.load(r".vscode\snake game\graphics\tail_up.png")
        self.tail_right = pygame.image.load(r".vscode\snake game\graphics\tail_right.png")
        self.tail_left = pygame.image.load(r".vscode\snake game\graphics\tail_left.png")
        self.tail_down = pygame.image.load(r".vscode\snake game\graphics\tail_down.png")
        self.head_up = pygame.image.load(r".vscode\snake game\graphics\head_up.png")
        self.head_right = pygame.image.load(r".vscode\snake game\graphics\head_right.png")
        self.head_left = pygame.image.load(r".vscode\snake game\graphics\head_left.png")
        self.head_down = pygame.image.load(r".vscode\snake game\graphics\head_down.png")
        self.body_vertical = pygame.image.load(r".vscode\snake game\graphics\body_vertical.png")
        self.body_tr = pygame.image.load(r".vscode\snake game\graphics\body_tr.png")
        self.body_tl = pygame.image.load(r".vscode\snake game\graphics\body_tl.png")
        self.body_horizontal = pygame.image.load(r".vscode\snake game\graphics\body_horizontal.png")
        self.body_br = pygame.image.load(r".vscode\snake game\graphics\body_br.png")
        self.body_bl = pygame.image.load(r".vscode\snake game\graphics\body_bl.png")
        self.crunch_sound = pygame.mixer.Sound(r".vscode\snake game\sound\crunch.wav")


    def draw_snake(self):
        self.head_graphics()
        self.tail_graphics()
        for index, block in enumerate(self.body):
            rect = pygame.Rect(int(block.x * cell_size) , int(block.y * cell_size) , cell_size , cell_size)
            if index == 0:
               screen.blit(self.head , rect)
            elif index == len(self.body)-1:
                screen.blit(self.tail,rect)
            else:
                previous_block = self.body[index +1] - block
                next_block = self.body[index - 1] - block
                if previous_block.x == next_block.x:            # snake is moving vertical
                    screen.blit(self.body_vertical,rect)
                elif previous_block.y == next_block.y:
                    screen.blit(self.body_horizontal,rect)
                else:
                    if previous_block.x == -1 and next_block.y == -1 or previous_block.y == -1 and next_block.x == -1:
                        screen.blit(self.body_tl,rect)
                    elif previous_block.x == -1 and next_block.y == 1 or next_block.x == -1 and previous_block.y == 1:
                        screen.blit(self.body_bl,rect)
                    elif previous_block.x == 1 and next_block.y == -1 or previous_block.y == -1 and next_block.x == 1:
                        screen.blit(self.body_tr,rect)
                    elif previous_block.x == 1 and next_block.y == 1 or previous_block.y == 1 and next_block.x == 1:
                        screen.blit(self.body_br,rect)


    def move_snake(self):
        if self.new_block == True:
            body_copy = self.body[:]
            body_copy.insert(0,body_copy[0]+self.direction)
            self.body = body_copy[:]
            self.new_block = False

        if self.new_block == False:
            body_copy = self.body[:-1]
            body_copy.insert(0,body_copy[0]+self.direction)
            self.body = body_copy[:]
        

    def check_fail(self):
        if (not 0 <= self.body[0].x < cell_num) or (not 0 <=self.body[0].y < cell_num):
            sys.exit()
        for block in self.body[1:]:
            if self.body[0] == block:
                sys.exit()

    def head_graphics(self):
        sub_vec = self.body[0] - self.body[1]
        if sub_vec == Vector2(1,0):
            self.head = self.head_right
        elif sub_vec == Vector2(-1,0):
            self.head = self.head_left
        elif sub_vec == Vector2(0,1):
            self.head = self.head_down
        elif sub_vec == Vector2(0,-1):
            self.head = self.head_up

    def tail_graphics(self):
        sub_vec = self.body[-1] - self.body[-2]
        if sub_vec == Vector2(1,0):
            self.tail = self.tail_right
        elif sub_vec == Vector2(-1,0):
            self.tail = self.tail_left
        elif sub_vec == Vector2(0,1):
            self.tail = self.tail_down
        elif sub_vec == Vector2(0,-1):
            self.tail = self.tail_up

    def play_crunch_sound(self):
        self.crunch_sound.play()




class Fruit:
    def __init__(self):
        self.randomize()
    def draw_fruit(self,screen):
        self.fruit_rect = pygame.Rect(int(self.x*cell_size),int(self.y*cell_size),cell_size,cell_size)
       # pygame.draw.rect(screen,(126,166,114),self.fruit_rect)
        screen.blit(image,self.fruit_rect)

    def randomize(self):
        self.x = random.randint(0,cell_num-1)
        self.y = random.randint(0,cell_num-1)
        self.pos = Vector2(self.x,self.y)

class Main:
    def __init__(self):
        self.snake = Snake()
        self.fruit = Fruit()
    def update(self):
        self.snake.move_snake()
        self.check_collision()
        self.snake.check_fail()
    def draw_elements(self,screen):
        self.draw_grass()
        self.snake.draw_snake()
        self.fruit.draw_fruit(screen)
        self.draw_text()
    def check_collision(self):
        if self.snake.body[0] == self.fruit.pos:
            self.snake.new_block = True
            self.fruit.randomize()
            self.snake.play_crunch_sound()
        for block in self.snake.body[1:]:
            if self.fruit.pos == block:
                self.fruit.randomize()
    def draw_grass(self):
        grass_colour = (167,209,61)
        for row in range(cell_num):
            if row % 2 == 0:
                for i in range (0,cell_num,2):
                    rect = pygame.Rect(i*cell_size , row * cell_size , cell_size , cell_size )
                    pygame.draw.rect(screen,grass_colour,rect)
            else:
                if row % 2 != 0:
                    for i in range (1,cell_num,2):
                        rect = pygame.Rect(i*cell_size , row * cell_size , cell_size , cell_size )
                        pygame.draw.rect(screen,grass_colour,rect)

    def draw_text(self):
        score_text = str(len(self.snake.body)-3)
        score_surface = game_font.render(score_text,True,(56,74,12))
        score_x = int(cell_num * cell_size) - 60
        score_y = int(cell_num * cell_size) - 60
        score_rect = score_surface.get_rect(center = (score_x,score_y,))
        screen.blit(score_surface,score_rect)
        apple_rect = image.get_rect(midright = (score_rect.left,score_rect.centery))
        screen.blit(image,apple_rect)


pygame.mixer.pre_init(44100,-16,2,512)
pygame.init()
image = pygame.image.load(r".vscode\snake game\graphics\apple.png")
game_font = pygame.font.Font(r'.vscode\snake game\poetsen_one\PoetsenOne-Regular.ttf',25)
cell_size = 40
cell_num = 20
screen = pygame.display.set_mode((cell_size*cell_num,cell_size*cell_num))
pygame.display.set_caption("Snake Game")
screen.fill((175,215,70))
SCREEN_UPDATE = pygame.USEREVENT
pygame.time.set_timer(SCREEN_UPDATE,150)
main_game = Main()

while True:
    screen.fill((175,215,70))
    main_game.draw_elements(screen)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            sys.exit()
        if event.type == SCREEN_UPDATE:
            main_game.update()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP and main_game.snake.direction.y != 1:
                main_game.snake.direction = Vector2(0,-1)
            elif event.key == pygame.K_DOWN and main_game.snake.direction.y != -1:
                main_game.snake.direction = Vector2(0,1)
            elif event.key == pygame.K_RIGHT and main_game.snake.direction.x != -1:
                main_game.snake.direction = Vector2(1,0)
            elif event.key == pygame.K_LEFT and main_game.snake.direction.x != 1:
                main_game.snake.direction = Vector2(-1,0)
       
    pygame.display.flip()