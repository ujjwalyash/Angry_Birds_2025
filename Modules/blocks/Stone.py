import pygame
from .. import Physics_Entity, physics_config

class object:
    def __init__(self, position):
        
        self.width = 35
        self.height = 35
        #path from where main.py is run not where Ice.py is
        sprite_sheet = pygame.image.load("Media/images/block.png")
        self.image_1 = pygame.Surface(size=(84, 84))
        self.image_1.set_colorkey((0, 0, 0))
        self.image_2 = pygame.Surface(size=(84, 84))
        self.image_2.set_colorkey((0, 0, 0))
        self.image_3 = pygame.Surface(size=(84, 84))
        self.image_3.set_colorkey((0, 0, 0))
        self.image_4 = pygame.Surface(size=(84, 84))
        self.image_4.set_colorkey((0, 0, 0))
        #next block will be (84, 0, 84, 84) {0 to 83 = 84}
        self.image_1.blit(sprite_sheet, area=(84, 84, 84, 84))
        self.image_1 = pygame.transform.scale(self.image_1, (self.height, self.width))
        self.image_2.blit(sprite_sheet, area=(84, 168, 84, 84))
        self.image_2 = pygame.transform.scale(self.image_2, (self.height, self.width))
        self.image_3.blit(sprite_sheet, area=(84, 252, 84, 84))
        self.image_3 = pygame.transform.scale(self.image_3, (self.height, self.width))
        self.image_4.blit(sprite_sheet, area=(84, 336, 84, 84))
        self.image_4 = pygame.transform.scale(self.image_4, (self.height, self.width))

        self.image = self.image_1
        self.image_size = self.image.get_size()
        self.mask = pygame.mask.Mask((self.width*physics_config.mask_scaling, self.height*physics_config.mask_scaling), fill=True)
        #write [0, 0] everytime instead of using default arguments in the __init__ of physics enity
        self.health = 2500
        self.physics_entity = Physics_Entity.physics_entity(mask=self.mask, health=self.health, name="stone", type="block", mass=20 , restitution=0.2, impulse_power=2,impulse_constant_scale = 1, horizontal_friction = 30, width=self.image_size[0], height=self.image_size[1], position=position, velocity=[0, 0])
    
    def handle_collisions(self, objects_to_check, time):
        self.physics_entity.handle_collisions(objects_to_check, time)

    def move(self, time):
        self.physics_entity.move(time)

    def check_health(self):
        health_ratio = self.physics_entity.health/self.health
        if health_ratio > 0.75:
            self.image = self.image_1
        elif health_ratio > 0.5:
            self.image = self.image_2
        elif health_ratio > 0.25:
            self.image = self.image_3
        else:
            self.image = self.image_4
        return self.physics_entity.check_health()


    def render(self, screen):
        screen.blit(self.image, self.physics_entity.position)

        #coords for overlap is relative
        # screen.blit(self.physics_entity.overlap_mask.to_surface(setcolor=(255, 255, 255, 255), unsetcolor=(0, 0, 0, 0)), self.physics_entity.position)
        
        # if self.physics_entity.fixed_prev:
        #     pygame.draw.rect(screen, (255, 0, 0), (self.physics_entity.position[0], self.physics_entity.position[1], self.width, self.height), 2)