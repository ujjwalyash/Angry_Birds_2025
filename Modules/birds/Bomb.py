import pygame
from .. import Physics_Entity, physics_config, utils

class object:
    def __init__(self, position):
        self.image = pygame.image.load("Media/images/bomb.png")
        self.image = pygame.transform.scale(self.image, (40, 60))
        self.image_size = self.image.get_size()
        self.name = "bomb"

        temp_surf = pygame.Surface((40, 60))
        #width=0 makes filled circle
        pygame.draw.rect(temp_surf, (0, 0, 255), (0, 20, 40, 40), width=0)
        temp_surf.set_colorkey((0, 0, 0))
        self.mask = pygame.mask.from_surface(temp_surf)
        #write [0, 0] everytime instead of using default arguments in the __init__ of physics enity
        self.physics_entity = Physics_Entity.physics_entity(mask=self.mask, health=6000,name=self.name, mass=10,type="bird", restitution=0.4, horizontal_friction=18, impulse_power=2, width=self.image_size[0], height=self.image_size[1], position=position, velocity=[0, 0])
        
        self.rect_height = self.image_size[1]
        self.rect_width = self.image_size[0]
        self.rect = pygame.Rect(width=self.rect_width, height=self.rect_height)

        self.particle = pygame.Surface((8, 8))
        self.particle.fill((0, 0, 255))
        self.particle.set_colorkey((0, 0, 255))
        pygame.draw.rect(self.particle, color=(100, 100, 100), rect=(0, 0, 8, 8), width=2)

    def handle_collisions(self, objects_to_check, time):
        self.physics_entity.handle_collisions(objects_to_check, time)

    def move(self, time):
        self.physics_entity.move(time)

    def check_health(self):
        return self.physics_entity.check_health()

    def power_up(self):
        self.physics_entity.explode = True

    def render(self, screen):
        screen.blit(self.image, self.physics_entity.position)

        #coords for overlap is realtive
        # screen.blit(self.physics_entity.overlap_mask.to_surface(setcolor=(255, 255, 255, 255), unsetcolor=(0, 0, 0, 0)), self.physics_entity.position)

        # if self.physics_entity.fixed_prev:
        #     pygame.draw.rect(screen, (255, 0, 0), (self.physics_entity.position[0], self.physics_entity.position[1], self.rect_width, self.rect_height), 2)