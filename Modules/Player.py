import pygame
from . import Sling, utils

class player:
    def __init__(self, birds, blocks, virtual_screen_size, fps, position, name):
        self.deck = []
        self.blocks = blocks
        self.fps = fps
        self.name = name
        #creating the sling object
        self.virtual_screen_size = virtual_screen_size
        self.sling = Sling.sling(self.virtual_screen_size, birds)
        #active when time to make a move
        self.active = False
        if position == "right":
            #make the birds face the opposite way
            self.sling.invert(self.virtual_screen_size)

        self.sling_pos = self.sling.position
        self.particles = []
        self.last_launched_bird = None
        
    
    def update(self, screen_size, virtual_screen_size, time):
       
        self.sling.update(screen_size, virtual_screen_size)

        n = len(self.deck)
        indices_to_remove = []
        for i in range(n):
            #checking for birds to remove
            if not self.deck[i].check_health():
                indices_to_remove.append(i)
            self.deck[i].move(time)
        # reversing list required, if we pop from start after popping 1 block the indices change removing unindented blocks
        for i in indices_to_remove[::-1]:
            # print("i", i)
            self.deck.pop(i)


        n = len(self.blocks)
        indices_to_remove = []
        for i in range(n):
            if not self.blocks[i].check_health():
                indices_to_remove.append(i)
            self.blocks[i].move(time)
        # reversing list required, if we pop from start after popping 1 block the indices change removing unindented blocks
        for i in indices_to_remove[::-1]:
            # print("i", i)
            self.blocks.pop(i)
        return 0

    def launch(self):
        self.particles = []
        self.last_launched_bird = self.sling.bird
        self.sling.launch(self.deck)
        
    def render_blocks(self, screen, game_status):
        
        if game_status == 0:
            for bird in self.deck:
                bird.render(screen)
            for block in self.blocks:
                block.render(screen)

    def render_sling(self, screen, game_status):
        #drawing the sling
        self.sling.render(screen, game_status)
    
    def render_particles(self, screen):
        
        if self.last_launched_bird != None:

            #after bird dies the object still stays but move funnction isnt called on it so it remains still ie no extra particles get added
            if len(self.particles) == 0:
                x = self.last_launched_bird.physics_entity.image_center[0] 
                y = self.last_launched_bird.physics_entity.image_center[1]
                self.particles.append((x , y))            

            elif utils.distance(self.last_launched_bird.physics_entity.image_center, self.particles[-1]) > 50:    
                #this lead to a reference to the position not a copy
                # self.last_launched_bird.particles.append(self.last_launched_bird.physics_entity.position)
                # so did this instead
                x = self.last_launched_bird.physics_entity.image_center[0] 
                y = self.last_launched_bird.physics_entity.image_center[1]
                self.particles.append((x , y))

            for position in self.particles:
                screen.blit(self.last_launched_bird.particle, position)
