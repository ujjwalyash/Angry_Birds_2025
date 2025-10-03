import pygame
from . import physics_config, utils
import random
from .birds import Red, Bomb, Chuck, Blue

class sling:
    def __init__(self, virtual_screen_size, birds):

        self.sling_scale_x = 22
        self.sling_scale_y = 10
        self.image = pygame.image.load("Media/images/sling.png").convert_alpha()
        self.image = pygame.transform.scale(self.image, 
                                            (virtual_screen_size[0]//self.sling_scale_x, 
                                             virtual_screen_size[1]//self.sling_scale_y))
        self.image_position = [virtual_screen_size[0]*3/16, 702 - self.image.get_height()]
        #getting from top left corner to middle of the two sling arms
        self.position = [self.image_position[0] + 28, self.image_position[1] + 12]
        self.bird = None
        self.active =  False
        self.base_spring_constant = 5
        self.max_length = 120
        self.sling_pos_scale = 1/2
        self.inverted = False

        #initial lot of birds
        self.birds = birds

    def add(self, bird):
        self.bird = bird
        if self.bird.name == "bomb":
            self.sling_pos_scale = 3/4
        else:
            self.sling_pos_scale = 1/2

    def activate(self, bird_index):
        self.bird = self.birds[bird_index]
        self.birds.pop(bird_index)
        if self.bird.name == "bomb":
            self.sling_pos_scale = 3/4
        else:
            self.sling_pos_scale = 1/2
        self.active = True
        
    def update(self, screen_size, virtual_screen_size):
        """
        moves the bird with the sling

        """
        if self.active:
            mouse_pos = utils.rescale_main_to_virtual(pygame.mouse.get_pos(), screen_size, virtual_screen_size)
            if self.inverted:
                spring_length = utils.distance((mouse_pos[0] + self.bird.image.get_width(), mouse_pos[1]), self.position)
            else:
                spring_length = utils.distance(mouse_pos, self.position)
            if spring_length < self.max_length:
                self.bird.physics_entity.position[0] = mouse_pos[0]
                self.bird.physics_entity.position[1] = min(mouse_pos[1], 702 - self.bird.image_size[1])
            else:
                scale_down = (self.max_length/spring_length)
                self.bird.physics_entity.position[0] = (mouse_pos[0] - self.position[0])*scale_down + self.position[0]
                self.bird.physics_entity.position[1] = min((mouse_pos[1] - self.position[1])*scale_down + self.position[1], 702 - self.bird.image_size[1])
        
    def launch(self, player_deck):

        match self.bird.name:
            case "bomb":
                spring_constant = self.base_spring_constant*2
            case "chuck":
                spring_constant = self.base_spring_constant
            case "red":
                spring_constant = self.base_spring_constant*2
            case "blue":
                spring_constant = self.base_spring_constant*2

        if self.inverted:
            #we want to calculate dist from the right end now not the left end so added + self.bird.image_size[0]
            self.bird.physics_entity.velocity[0] = (spring_constant/self.bird.physics_entity.mass)*(self.position[0] - self.bird.image_size[0] - self.bird.physics_entity.position[0])
            self.bird.physics_entity.velocity[1] = (spring_constant/self.bird.physics_entity.mass)*(self.position[1] - (self.bird.physics_entity.position[1] + self.bird.rect_height*self.sling_pos_scale))
        else:
            self.bird.physics_entity.velocity[0] = (spring_constant/self.bird.physics_entity.mass)*(self.position[0]  - self.bird.physics_entity.position[0])
            self.bird.physics_entity.velocity[1] = (spring_constant/self.bird.physics_entity.mass)*(self.position[1] - (self.bird.physics_entity.position[1] + self.bird.rect_height*self.sling_pos_scale))
        player_deck.append(self.bird)
        self.bird = None

        #adding new bird
        new_bird_type = random.randint(0, 3)
        match new_bird_type:
            case 0:
                self.birds.append(Red.object([0, 0]))
            case 1:
                self.birds.append(Bomb.object([0, 0]))
            case 2:
                self.birds.append(Chuck.object([0, 0]))            
            case 3:
                self.birds.append(Blue.object([0, 0]))

        if self.inverted:
            self.birds[-1].image = pygame.transform.flip(self.birds[-1].image, flip_x=True, flip_y=False)

    def render(self, screen, game_status):
        
        if self.active:
            if self.inverted:
                pygame.draw.line(screen, (50, 25, 0), (self.position[0] + 14.6, self.position[1]), (self.bird.physics_entity.position[0] + self.bird.image_size[0], self.bird.physics_entity.position[1] + self.bird.image_size[1]*self.sling_pos_scale), 10)
                self.bird.render(screen)
                pygame.draw.line(screen, (50, 25, 0), (self.position[0] - 14.2, self.position[1]), (self.bird.physics_entity.position[0] + self.bird.image_size[0], self.bird.physics_entity.position[1] + self.bird.image_size[1]*self.sling_pos_scale), 10)
           
            else:
                pygame.draw.line(screen, (50, 25, 0), (self.position[0] + 14.6, self.position[1]), (self.bird.physics_entity.position[0], self.bird.physics_entity.position[1] + self.bird.image_size[1]*self.sling_pos_scale), 10)
                self.bird.render(screen)
                pygame.draw.line(screen, (50, 25, 0), (self.position[0] - 14.2, self.position[1]), (self.bird.physics_entity.position[0], self.bird.physics_entity.position[1] + self.bird.image_size[1]*self.sling_pos_scale), 10)

            
        if game_status:
            for i in range(len(self.birds)):
                bird = self.birds[i]
                if self.inverted:
                    bird.physics_entity.position = [self.image_position[0] - (i+1)*50 + 250, 702 - bird.rect_height]
                else:
                    bird.physics_entity.position = [self.image_position[0] + (i+1)*50 - 250, 702 - bird.rect_height]
                bird.physics_entity.image_center = (bird.physics_entity.position[0] + bird.physics_entity.rect_width/2, bird.physics_entity.position[1] + bird.physics_entity.rect_height/2)
                bird.render(screen)
        screen.blit(self.image, self.image_position)

    def invert(self, virtual_screen_size):

        self.inverted = True
        #size*13/16 is dist from left end to right side of screen
        # moving the sling to the right
        self.image_position[0] = virtual_screen_size[0]*13/16 - self.image.get_width()

        #getting from top left corner to middle of the two sling arms
        self.position = [self.image_position[0] + 28, self.image_position[1] + 12]

        for i in range(len(self.birds)):
                self.birds[i].image = pygame.transform.flip(self.birds[i].image, flip_x=True, flip_y=False)