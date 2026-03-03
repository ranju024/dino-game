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
    pygame.image.load(os.path.join("Images", "Dino", "DinoRun1.png")), 
    pygame.image.load(os.path.join("Images", "Dino", "DinoRun2.png"))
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

class Dinosaur():
    X_POS = 80   # the x-position of the dinosaur; in chrome's dino game,
     # the dino is always at stationary position
    Y_POS = 310   # the y-position of the dinosaur

    def __init__(self):
        self.duck_img = DUCKING
        self.run_img = RUNNING
        self.jump_img = JUMPING

        self.dino_duck = False # initiall, the dino is neither ducking nor jumping
        self.dino_run = True
        self.dino_jump = False

        self.step_index = 0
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
        ...

    def run(self):
        self.image = self.run_img[self.step_index // 5]
        # This makes the index change only every 5 steps 
        # (e.g., steps 0, 1, 2, 3, 4 all result in index 0; 
        # steps 5, 6, 7, 8, 9 all result in index 1; and so on).
        # creating a visible and smooth animation rather than a blur.

        self.dino_rect = self.image.get_rect()
        self.dino_rect.x = self.X_POS  
        self.dino_rect.y = self.Y_POS

        self.step_index += 1
    
    def jump(self):
        ...

    def draw(self, SCREEN):
         ''' Blits the image onto the screen '''
         SCREEN.blit(self.image, (self.dino_rect.x, self.dino_rect.y))

def main():
    running = True
    clock = pygame.time.Clock()  # to time my game
    # adding player to my game, the player is an instance of the class Dinosaur
    player = Dinosaur()
    print("hekf")
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        SCREEN.fill((255,255,255))
        userInput = pygame.key.get_pressed()
        # SCREEN.blit(RUNNING[1], (200,200))

        player.draw(SCREEN) # draws the dinosaur on the screen
        player.update(userInput)  # the update() function updates the dino on every while loop iteration

        ''' Here, clock.tick(30) is a Pygame function called once per frame in a game loop 
        to limit the framerate to 30 frames per second (FPS). 
        It calculates the milliseconds passed since the last call 
        and pauses the program if necessary to maintain this speed, 
        ensuring consistent game speed.'''
        clock.tick(30) # set the timing of the game
        pygame.display.flip()
main()
pygame.quit()