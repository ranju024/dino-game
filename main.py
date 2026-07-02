import pygame
import os
import random

os.environ['SDL_VIDEO_CENTERED'] = '1'

pygame.init()
pygame.display.set_caption('Pterodactyle')

# global constants (ALL_CAPS_WITH_UNDERSCORES)
SCREEN_WIDTH, SCREEN_HEIGHT = 1000, 600
SCREEN = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

# You should use os.path.join() for loading images in Pygame, 
# as it ensures your code is compatible across different operating systems.
RUNNING = [
    pygame.image.load(os.path.join("Images", "Dino", "DinoRun1.png")),  # left leg
    pygame.image.load(os.path.join("Images", "Dino", "DinoRun2.png"))   # right leg
]
JUMPING = pygame.image.load(os.path.join("Images", "Dino", "DinoJump.png"))
DUCKING = [
    pygame.image.load(os.path.join("Images", "Dino", "DinoDuck1.png")),
    pygame.image.load(os.path.join("Images", "Dino", "DinoDuck2.png"))
]
SMALL_CACTUS = [
    pygame.image.load(os.path.join("Images", "Cactus", "SmallCactus1.png")),
    pygame.image.load(os.path.join("Images", "Cactus", "SmallCactus2.png")),
    pygame.image.load(os.path.join("Images", "Cactus", "SmallCactus3.png"))
]
LARGE_CACTUS = [
    pygame.image.load(os.path.join("Images", "Cactus", "LargeCactus1.png")),
    pygame.image.load(os.path.join("Images", "Cactus", "LargeCactus2.png")),
    pygame.image.load(os.path.join("Images", "Cactus", "LargeCactus3.png"))
]
# the pterodactyle
BIRD = [
    pygame.image.load(os.path.join("Images", "Bird", "Bird1.png")),
    pygame.image.load(os.path.join("Images", "Bird", "Bird2.png"))
]
CLOUD = pygame.image.load(os.path.join("Images", "Others", "Cloud.png"))

BG = pygame.image.load(os.path.join("Images", "Others", "Track.png")) # the background image

class Dinosaur:
    # the dino is always at stationary position
    X_POS = 80   # the x-position of the dinosaur; in chrome's dino game,
    Y_POS = 310   # the y-position of the dinosaur
    Y_POS_DUCK = 340  # the y-position of the dino when it bends down/ducks

    JUMP_VEL = 8.5 # the velocity of the dino is 8.5 pixel per while loop iteration as soon as it leaves the ground to jump

    def __init__(self):
        self.duck_img = DUCKING
        self.run_img = RUNNING
        self.jump_img = JUMPING

        self.dino_duck = False # initiall, the dino is neither ducking nor jumping
        self.dino_run = True
        self.dino_jump = False

        self.step_index = 0
        self.jump_vel = self.JUMP_VEL
        self.image = self.run_img[0]
        self.dino_rect = self.image.get_rect()  # rectangle of the size of the image; initially at (0, 0)
        # setting (x,y) for the rectangle. the Rect is where the dino is
        self.dino_rect.x = self.X_POS  
        self.dino_rect.y = self.Y_POS

    def update(self, userInput): 
        ''' Updates the dino on every while loop iteration on the main() function'''
        # check the dino's current state and call corresponding function
        if self.dino_duck:
            self.duck()
        if self.dino_run:
            self.run()
        if self.dino_jump:
            self.jump()

        if self.step_index >= 10: # reset step_index every 10 steps
            self.step_index = 0 

        if userInput[pygame.K_UP] and not self.dino_jump:
            self.dino_duck = False 
            self.dino_run = False
            self.dino_jump = True
        elif userInput[pygame.K_DOWN] and not self.dino_jump:
            self.dino_duck = True
            self.dino_run = False
            self.dino_jump = False
        elif not (self.dino_jump or userInput[pygame.K_DOWN]):
            self.dino_duck = False
            self.dino_run = True
            self.dino_jump = False

    def duck(self):
        self.image = self.duck_img[self.step_index // 5]
        self.dino_rect = self.image.get_rect()
        self.dino_rect.x = self.X_POS
        self.dino_rect.y = self.Y_POS_DUCK
        self.step_index += 1


    def run(self):
        self.image = self.run_img[self.step_index // 5]
        # This makes the index change only every 5 steps 
        # (e.g., steps 0, 1, 2, 3, 4 all result in index 0; 
        # steps 5, 6, 7, 8, 9 all result in index 1 ).
        # creating a visible and smooth animation rather than a blur.

        self.dino_rect = self.image.get_rect()
        self.dino_rect.x = self.X_POS  
        self.dino_rect.y = self.Y_POS

        self.step_index += 1
    
    def jump(self):
        self.image = self.jump_img
        # if the dino's JUMP state is currently True
        if self.dino_jump:
            self.dino_rect.y -= self.jump_vel * 4  # decreasing the y-position of the dinosaur
            self.jump_vel -= 0.8  # decrease jump velocity as the dino jumps upwards
            # at the top, jump-vel = 0, then as it moves downwards, jump vel becomes negative representing downwards vector

        # as soon as jump_vel reaches -8.5 while going downwards
        if self.jump_vel < -self.JUMP_VEL:
            self.dino_jump = False  # set jump state to False as the dino reaches the ground
            self.jump_vel = self.JUMP_VEL  # reset jump velocity to 8.5


    def draw(self, SCREEN):
         ''' Blits the image onto the screen '''
         SCREEN.blit(self.image, (self.dino_rect.x, self.dino_rect.y))

class Cloud:
    def __init__(self):
        self.x = SCREEN_WIDTH + random.randint(800, 1000)  # spawn cloud off-screen to the right
        self.y = random.randint(50, 100)  # x-coordinate of cloud
        self.image = CLOUD
        self.width = self.image.get_width() 

    def update(self):
        ''' Move the cloud from right-side towards left'''
        self.x -= game_speed
        if self.x < -self.width:
            self.x = SCREEN_WIDTH + random.randint(2500, 3000)
            self.y = random.randint(50, 100)

    def draw(self, SCREEN):
        SCREEN.blit(self.image, (self.x, self.y))

class Obstacle:
    def __init__(self, image, type):
        self.image = image
        self.type = type
        self.rect = self.image[self.type].get_rect()
        self.rect.x = SCREEN_WIDTH

    def update(self):
        '''' Decreases x-coordinate of the obstacle by game speed'''
        self.rect.x -= game_speed
        if self.rect.x < -self.rect.width:
            ''' Removes the obstacle as soon as it moves to the left-hand-side'''
            obstacles.pop()

    def draw(self, SCREEN):
        SCREEN.blit(self.image[self.type], self.rect)

class SmallCactus(Obstacle):
    def __init__(self, image):
        self.type = random.randint(0, 2)
        super().__init__(image, self.type)
        self.rect.y = 325

class LargeCactus(Obstacle):
    def __init__(self, image):
        self.type = random.randint(0, 2)
        super().__init__(image, self.type)
        self.rect.y = 300

class Bird(Obstacle):
    ''' The bird flaps its wings and is animated '''
    def __init__(self, image):
        self.type = 0
        super().__init__(image, self.type)
        self.rect.y = 250
        self.index = 0

    def draw(self, SCREEN):
        if self.index >= 9:
            self.index = 0
        SCREEN.blit(self.image[self.index//5], self.rect)
        self.index += 1  

def main():
    running = True
    # game_speed keeps track of how fast everything is moving on screen
    global game_speed, x_pos_bg, y_pos_bg, points, obstacles
    clock = pygame.time.Clock()  # to time my game
    # adding player to my game, the player is an instance of the class Dinosaur
    player = Dinosaur()
    cloud = Cloud()  # instance of the class Cloud
    game_speed = 14
    x_pos_bg = 0
    y_pos_bg = 380
    points = 0
    font = pygame.font.Font('freesansbold.ttf', 20)
    obstacles = []
    death_count = 0

    def score():
        global points, game_speed
        points += 1  # increment points by 1 everytime score function is called
        if points % 100 == 0:
            ''' increment game speed by 1 when points increase by 100'''
            game_speed += 1
        
        text = font.render("Points: "+ str(points), True, (0, 0, 0))
        textRect = text.get_rect()
        textRect.center = (SCREEN_WIDTH - 100, 40)
        SCREEN.blit(text, textRect)


    def background():
        global x_pos_bg, y_pos_bg
        image_width = BG.get_width()
        SCREEN.blit(BG, (x_pos_bg, y_pos_bg))
        SCREEN.blit(BG, (image_width + x_pos_bg, y_pos_bg))  # bg's width is less than screen's width so..
        
        # whenever one bg image goes off screen, another one is added right after
        if x_pos_bg <= -image_width:
            SCREEN.blit(BG, (image_width + x_pos_bg, y_pos_bg))
            x_pos_bg = 0
        x_pos_bg -= game_speed

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        SCREEN.fill((255,255,255))
        userInput = pygame.key.get_pressed()
        # SCREEN.blit(RUNNING[1], (200,200))

        player.draw(SCREEN) # draws the dinosaur on the screen
        player.update(userInput)  # the update() function updates the dino on every while loop iteration

        if len(obstacles) == 0:
            if random.randint(0, 2) == 0:
                obstacles.append(SmallCactus(SMALL_CACTUS))
            elif random.randint(0, 2) == 1:
                obstacles.append(LargeCactus(LARGE_CACTUS))
            elif random.randint(0, 2) == 2:
                obstacles.append(Bird(BIRD))

        for obstacle in obstacles:
            obstacle.draw(SCREEN)
            obstacle.update()
            if player.dino_rect.colliderect(obstacle.rect):
                ''' turn hitbox to red color when rectangle of dino image collides with rect of an obstacle image'''
                # pygame.draw.rect(SCREEN, (255, 0, 0), player.dino_rect, 2)
                pygame.time.delay(2000)  # add time delay of 2seconds before going back to main menu
                death_count += 1
                menu(death_count)


        background() 

        cloud.draw(SCREEN)  # draws a cloud on the screen
        cloud.update()

        score()

        ''' Here, clock.tick(30) is a Pygame function called once per frame in a game loop 
        to limit the framerate to 30 frames per second (FPS). 
        It calculates the milliseconds passed since the last call 
        and pauses the program if necessary to maintain this speed, 
        ensuring consistent game speed.'''
        clock.tick(30) # set the timing of the game
        pygame.display.flip()

def menu(death_count):
    global points
    running = True
    while running:
        SCREEN.fill((255,255,255))
        font = pygame.font.Font('freesansbold.ttf', 30)

        if death_count == 0:  # at start
            text = font.render("Press any Key to Start", True, (0, 0, 0))
        elif death_count > 0:  # played a couple of rounds
            text = font.render("Press any Key to Restart", True, (0, 0, 0))
            score = font.render("Your Score: " + str(points), True, (0, 0, 0))
            scoreRect = score.get_rect()
            scoreRect.center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 50)
            SCREEN.blit(score, scoreRect)
        textRect = text.get_rect()
        textRect.center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
        SCREEN.blit(text, textRect)
        SCREEN.blit(RUNNING[0], (SCREEN_WIDTH // 2 - 20, SCREEN_HEIGHT // 2 - 140))
        pygame.display.update()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                running = False
            if event.type == pygame.KEYDOWN:
                main()

menu(death_count=0)