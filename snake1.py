import pygame, sys
import random
from pygame.math import Vector2


pygame.init() #starts uo all the pygame modules

title_font = pygame.font.Font(None, 70)
score_font = pygame.font.Font(None, 40)

cellSize = 25
numberOfCells = 25
OFFSET = 75 
#snake food--->
class Food:
    def __init__(self, snake_body):
        self.position = self.generate_random_pos(snake_body)

    def draw(self):
        food_rect = pygame.Rect(OFFSET + self.position.x*cellSize,OFFSET + self.position.y*cellSize,cellSize,cellSize)  
        pygame.draw.rect(screen, neonGreen, food_rect ) 

     #randominzing the position of the food 
    def generate_random_cell(self):
        x = random.randint(0, numberOfCells -1)
        y = random.randint(0, numberOfCells -1)
        return Vector2(x,y)

    def generate_random_pos(self, snake_body):
       
        position = self.generate_random_cell()
        while position in snake_body:
          position = self.generate_random_cell()  
        return position

#snakeeee🐍   
class Snake:
    def __init__(self):
     self.body = [Vector2(6,9), Vector2(5,9), Vector2(4,9)]
     self.direction = Vector2(1,0)  
     self.add_segment = False 

    def draw(self): #drawing the snakeuu
        for segment in self.body:
            segment_rect = (OFFSET + segment.x*cellSize,OFFSET + segment.y*cellSize, cellSize, cellSize)
            pygame.draw.rect(screen, Purple, segment_rect, 0, 7)

    #for moving the snakee 
    def update(self):
        self.body.insert(0, self.body[0] + self.direction)
        if self.add_segment == True:
            self.add_segment = False
        
        else:
            self.body = self.body[:-1] #removing the last segment of the snake's body

    def reset(self):
        self.body = [Vector2(6,9), Vector2(5,9), Vector2(4,9)]  
        self.direction = Vector2(1,0)      
    
            
class Game:
    def __init__(self):
        self.snake = Snake()
        self.food = Food(self.snake.body)
        self.state = "RUNNING"
        self.score = 0

    def draw(self):
        self.food.draw()
        self.snake.draw()

    def update(self):
        if self.state == "RUNNING":
            self.snake.update()
            self.check_collision_with_food()
            self.check_collision_with_edges()
            self.check_collision_with_tail()
        

    def check_collision_with_food(self):
        if self.snake.body[0] == self.food.position:
            self.food.position = self.food.generate_random_pos(self.snake.body)
            self.snake.add_segment = True
            self.score += 1

    def check_collision_with_edges(self):
        if self.snake.body[0].x == numberOfCells or self.snake.body[0] == -1:
            self.game_over()
        if self.snake.body[0].y == numberOfCells or self.snake.body[0].y == -1:
            self.game_over()

    def game_over(self):
        self.snake.reset()
        self.food.position = self.food.generate_random_pos(self.snake.body)
        self.state = "STOPPED"
        self.score = 0

    def check_collision_with_tail(self):
        headless_body = self.snake.body[1:]
        if self.snake.body[0] in headless_body:
            self.game_over()


screen = pygame.display.set_mode((2*OFFSET + cellSize*numberOfCells,2*OFFSET + cellSize*numberOfCells))#screen size for game

pygame.display.set_caption("yashti's snake game")

clock = pygame.time.Clock()

BLACK =(0,0,0)
neonGreen = (57, 255, 20)
Purple = (191, 0, 255)
GREY = (30,30,30)
neon_orange = (255, 91, 0)

game = Game()

snake_update = pygame.USEREVENT
pygame.time.set_timer(snake_update, 200)

#game loop
while True: 
    for event in pygame.event.get():
        if event.type == snake_update:
            game.update()
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.KEYDOWN:
            if game.state == "STOPPED":
                game.state = "RUNNING"
            if event.key == pygame.K_UP and game.snake.direction != Vector2(0, 1):
                game.snake.direction = Vector2(0, -1)
            if event.key == pygame.K_DOWN and game.snake.direction != Vector2(0, -1):
                game.snake.direction = Vector2(0, 1)
            if event.key == pygame.K_LEFT and game.snake.direction != Vector2(1, 0):
                game.snake.direction = Vector2(-1, 0)
            if event.key == pygame.K_RIGHT and game.snake.direction != Vector2(-1,0):  
                game.snake.direction = Vector2(1, 0)       
            
     #drawing   
    screen.fill(BLACK) #backgroud colour
    pygame.draw.rect(screen, GREY, (OFFSET-5,OFFSET-5, cellSize*numberOfCells + 10, cellSize*numberOfCells + 10), 5)
    game.draw()
    title_surface = title_font.render("GLOW WORM", True,neon_orange)
    score_surface = score_font.render(str(game.score), True, neon_orange)
    screen.blit(title_surface, (OFFSET-5, 20))
    screen.blit(score_surface, (OFFSET-5, OFFSET + cellSize*numberOfCells + 10))
    pygame.display.update()       
    clock.tick(60)