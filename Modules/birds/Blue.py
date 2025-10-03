import pygame
from .. import Physics_Entity, physics_config, utils


class object:
    def __init__(self, position):
        self.image = pygame.image.load("Media/images/blue.png")
        self.image = pygame.transform.scale(self.image, (30, 30))
        self.image_size = self.image.get_size()
        self.name = "blue"
        self.mask = pygame.Mask((self.image_size), fill=True)
        #write [0, 0] everytime instead of using default arguments in the __init__ of physics enity
        self.physics_entity = Physics_Entity.physics_entity(mask=self.mask, health=2000, name=self.name, type="bird", mass=5, restitution=0.4, horizontal_friction=18, impulse_power=2, width=self.image_size[0], height=self.image_size[1], position=position, velocity=[0, 0])
        
        self.rect_height = self.image_size[1]
        self.rect_width = self.image_size[0]
        self.rect = pygame.Rect(width=self.rect_width, height=self.rect_height)

        self.particle = pygame.Surface((8, 8))
        self.particle.set_colorkey((0, 0, 0))
        #float coords not allowed
        pygame.draw.circle(self.particle, (0, 0, 127), (4, 4), 4, width=1)
        pygame.draw.circle(self.particle, (0, 0, 127), (4, 4), 1, width=1)

    def handle_collisions(self, objects_to_check, time):
        self.physics_entity.handle_collisions(objects_to_check, time)

    def move(self, time):
        self.physics_entity.move(time)

    def check_health(self):
        return self.physics_entity.check_health()
    
    def power_up(self):

        self.physics_entity.velocity = [0, 50]
        self.physics_entity.blue_activate = True

    def render(self, screen):
        screen.blit(self.image, self.physics_entity.position)

        #coords for overlap is realtive
        # screen.blit(self.physics_entity.overlap_mask.to_surface(setcolor=(255, 255, 255, 255), unsetcolor=(0, 0, 0, 0)), self.physics_entity.position)

        # if self.physics_entity.fixed_prev:
        #     pygame.draw.rect(screen, (255, 0, 0), (self.physics_entity.position[0], self.physics_entity.position[1], self.rect_width, self.rect_height), 2)