import pygame
from .. import Physics_Entity, physics_config, utils

class object:
    def __init__(self, position):
        self.image = pygame.image.load("Media/images/chuck.png")
        self.image = pygame.transform.scale(self.image, (30, 30))
        self.image_size = self.image.get_size()
        self.name = "chuck"
        self.mask = pygame.Mask((self.image_size[0]*physics_config.mask_scaling, self.image_size[1]*physics_config.mask_scaling), fill=True)
        #write [0, 0] everytime instead of using default arguments in the __init__ of physics enity
        self.physics_entity = Physics_Entity.physics_entity(mask=self.mask, health=2000, name=self.name,type="bird", mass=3, restitution=0.4, horizontal_friction=18, impulse_power=2, width=self.image_size[0], height=self.image_size[1], position=position, velocity=[0, 0])
        
        self.rect_height = self.image_size[1]
        self.rect_width = self.image_size[0]
        self.rect = pygame.Rect(width=self.rect_width, height=self.rect_height)

        particle_size=8
        self.particle = pygame.Surface((particle_size+2, particle_size+2))
        self.particle.set_colorkey((0, 0, 0))
        #float coords not allowed
        pygame.draw.lines(self.particle, (180, 180, 0), closed=True, points=[(particle_size, particle_size), (0, particle_size), (particle_size/2, 0), (particle_size, particle_size)], width=2)

    def handle_collisions(self, objects_to_check, time):
        self.physics_entity.handle_collisions(objects_to_check, time)

    def move(self, time):
        self.physics_entity.move(time)

    def check_health(self):
        return self.physics_entity.check_health()
    
    def power_up(self):
        self.physics_entity.chuck_activate = True
        self.physics_entity.health = 1
        self.mask = pygame.Mask((1, 1), fill=True)

        vel = pygame.math.Vector2(self.physics_entity.velocity)
        self.health = 5
        if vel.magnitude() != 0:
            vel.scale_to_length(300)
            self.physics_entity.velocity[0] += vel.x
            self.physics_entity.velocity[1] += vel.y

    def render(self, screen):
        screen.blit(self.image, self.physics_entity.position)
 
        # if self.physics_entity.fixed_prev:
        #     pygame.draw.rect(screen, (255, 0, 0), (self.physics_entity.position[0], self.physics_entity.position[1], self.rect_width, self.rect_height), 2)