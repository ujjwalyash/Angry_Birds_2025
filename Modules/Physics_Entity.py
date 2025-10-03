import pygame
from . import physics_config, utils

class physics_entity:
    #dont use default parameters, if used all the objects created will point to same position/list and kind of link up the birds
    def __init__(self, mask, mass, restitution, horizontal_friction, width, height, position, velocity, name, type, health,impulse_constant_scale=1,impulse_power=1):
        self.rect_height = height
        self.rect_width = width
        self.center = (self.rect_width/2, self.rect_height/2)
        self.position = position
        self.image_center = (self.position[0] + self.rect_width/2, self.position[1] + self.rect_height/2)
        self.velocity = velocity
        self.impulse = [0, 0]
        self.mass = mass
        self.health = health
        self.restitution = restitution
        self.restitution_with_ground = 0.2
        # this is mu*g not mu alone
        self.horizontal_friction = horizontal_friction
        self.impulse_constant = physics_config.impulse_constant*impulse_constant_scale
        self.impulse_power = impulse_power
        self.MS = physics_config.mask_scaling
        self.last_rel_vel = pygame.math.Vector2((1, 0))
        self.name = name
        self.type = type

        self.fixed_prev = False
        self.fixed_curr = False

        #for bomb
        self.explode = False
        #for chuck
        self.chuck_activate = False
        #for blue
        self.blue_activate = False

        self.mask = mask
        self.overlap_mask = pygame.mask.Mask((1,1))

    def handle_collisions(self, object_to_handle, time):

        if len(object_to_handle) == 0:
            self.overlap_mask.clear()
        else:    
            for obj in object_to_handle:
                self.overlap_mask = self.mask.overlap_mask(obj.mask, (obj.physics_entity.position[0]*self.MS - self.position[0]*self.MS, obj.physics_entity.position[1]*self.MS - self.position[1]*self.MS))
                overlap_count = self.overlap_mask.count()
                if overlap_count > 0:
                    rel_vel = pygame.math.Vector2(obj.physics_entity.velocity[0] - self.velocity[0], obj.physics_entity.velocity[1] - self.velocity[1])
                    rel_pos = pygame.math.Vector2((obj.physics_entity.position[0] - self.position[0], obj.physics_entity.position[1] - self.position[1]))
                    angle = rel_pos.angle_to((1, 0))
                    # finding the dir to apply the impulse in
                    if angle > 145 or angle < -145:
                        # dir to put impulse on us
                        #rightwards
                        dir = [1, 0]
                    elif angle > 125 or angle < -125:
                        if rel_pos[1] < 0:
                            #downwards
                            dir = [0.72, 0.72]
                        else:
                            #upwards
                            dir = [0.72, -0.72]
                    elif angle > 55 or angle < -55:
                        if rel_pos[1] < 0:
                            #downwards
                            dir = [0, 1]
                        else:
                            #upwards
                            dir = [0, -1]
                    elif angle > 35 or angle < -35:
                        if rel_pos[1] < 0:
                            #downwards
                            dir = [-0.72, 0.72]
                        else:
                            #upwards
                            dir = [-0.72, -0.72]
                    else:
                        dir = [-1, 0]

                    # fixing to ground if the block below was fixed to ground in the last frame
                    if obj.physics_entity.fixed_prev and self.rect_height >= obj.physics_entity.position[1] - self.position[1] >= self.rect_height*2/3 and overlap_count > 0 and abs(self.velocity[1]) < 5 and abs(self.image_center[0] - obj.physics_entity.image_center[0]) < self.rect_width*4/5:
                        self.fixed_curr = True

                    names = {self.name, obj.physics_entity.name}
                    types = {self.type, obj.physics_entity.type}
                    
                    #making ice slip
                    friction_to_use = 50
                    if "ice" in names:
                        friction_to_use = 15

                    # updating health, and using different impulse constants for different cases

                    imp_constant_to_use = self.impulse_constant
                    #bird-bird, block-block collision
                    if types == {"bird", "bird"}:
                        imp_constant_to_use *= 2
                        if obj.physics_entity.name == "chuck" and obj.physics_entity.chuck_activate:
                            self.health = 0
                        self.health -= abs(self.impulse[0])/200
                        self.health -= abs(self.impulse[1])/200

                    elif types == {"block", "block"}:
                        imp_constant_to_use *= 3

                        #by this point grav not added so no prob
                        #also for blocks on ground they have fixed_curr false till now so 2nd condition
                        if not self.fixed_curr and not self.position[1] == 702 - self.rect_height and abs(self.impulse[1]) < 40:
                            impulse_y = self.impulse[1]
                        else:
                            impulse_y = 0

                        if self.fixed_prev and obj.physics_entity.fixed_prev:
                            self.health -= abs(self.impulse[0])/200
                        else:
                            self.health -= abs(self.impulse[0])/30
                        self.health -= abs(impulse_y)/30

                        #now bird-block remain
                    else:
                        #bird-block friction
                        friction_to_use = 10
                        #chuck-block collisions
                        if "chuck" in names:
                            imp_constant_to_use *= 3
                            if self.chuck_activate and self.name == "chuck":
                                obj.physics_entity.health = 0
                                self.health -= 1
                                continue
                            # chuck does more damage to wood
                            elif "wood" == self.name:
                                self.health -= (overlap_count**self.impulse_power)*imp_constant_to_use/15

                        elif "bomb" in names:
                            imp_constant_to_use *= 2

                            if "stone" == self.name:
                                self.health -= (overlap_count**self.impulse_power)*imp_constant_to_use/15

                        elif "blue" in names:
                            imp_constant_to_use *= 2

                            if "ice" == self.name:
                                self.health -= (overlap_count**self.impulse_power)*imp_constant_to_use/15
                            elif self.blue_activate == True:
                                self.explode = True

                        elif "red" in names:
                            imp_constant_to_use *= 2
                            if self.type == "block":
                                self.health -= (overlap_count**self.impulse_power)*imp_constant_to_use/15

                        self.health -= (overlap_count**self.impulse_power)*imp_constant_to_use/10

                    impulse = (overlap_count**self.impulse_power)*imp_constant_to_use
                    self.cal_impulses_for_collisions(friction_to_use, rel_vel, impulse, dir, time)

            # explodes chuck and blue when required 
            if self.explode:
                if self.name == "blue":
                    constant = (10**6)*2
                    impact_distance = 150
                else:
                    constant = (10**6)*3
                    impact_distance = 100

                for obj in object_to_handle:

                    bomb_center = self.image_center
                    obj_center = obj.physics_entity.image_center
                    dist = utils.distance(bomb_center, obj_center)
                    if dist < impact_distance:
                        dir = pygame.math.Vector2((obj_center[0] - bomb_center[0], obj_center[1] - bomb_center[1]))
                        dir.scale_to_length(constant/dist)
                        obj.physics_entity.impulse[0] += dir[0]
                        if obj.physics_entity.position[1] == 702 - obj.physics_entity.rect_height:
                            obj.physics_entity.impulse[1] -= dir[1]
                        else:
                            obj.physics_entity.impulse[1] += dir[1]
                self.health = 0
                self.explode = False

    def cal_impulses_for_collisions(self, friction_coeff, rel_vel, impulse, dir, time):
                
        #handling collision
        if rel_vel[1]*dir[1] >= 0:
            self.impulse[1] += dir[1]*impulse
        else:
            self.impulse[1] += dir[1]*impulse*self.restitution
        #handling collision
        if rel_vel[0]*dir[0] >= 0:
            self.impulse[0] += dir[0]*impulse
        else:
            self.impulse[0] += dir[0]*impulse*self.restitution

        rel_fric_threshold = 1
        if dir[0] == 0:
            #handling friction
            if rel_vel[0] > rel_fric_threshold:
                #updating velocity not impulse b/c dont want friction to do damage
                self.velocity[0] += min(friction_coeff*impulse*time, rel_vel[0])

            elif rel_vel[0] < -rel_fric_threshold:
                self.velocity[0] += max(-friction_coeff*impulse*time, rel_vel[0])

        elif dir[1] == 0:
            #handling friction
 
            if rel_vel[1] > rel_fric_threshold:
                self.impulse[1] += self.horizontal_friction*impulse/10

            elif rel_vel[1] < -rel_fric_threshold: 
                self.impulse[1] += -self.horizontal_friction*impulse/10

    def check_health(self):

        if self.health <= 0:
            return 0
        return 1

    def move(self, time):
        
        # when fps drops below 25( physics_config.gravity*time > {infinite bounce threshold = 2} ) 
        # the delta V due to gravity becomes large and the entity never comes to a stop, the line below fixes this
        # side effect: below 25 fps game slows down since (delta real_time > 1/25)
        time = min(1/25, time)*physics_config.game_speed

        # collision with ground
        if self.position[1] >= 702 - self.rect_height:
            if self.name == "blue" and self.blue_activate:
                #if blues falls to ground without touching any block and being activated explode it
                self.explode = True
            self.position[1] = 702 - self.rect_height
            #revesing vel if it is in ground with downward velocity
            if self.velocity[1] > 1:
                self.health -= (1+self.restitution)*abs(self.velocity[1])*self.mass
                self.velocity[1] = -self.velocity[1] * self.restitution_with_ground
            #fixing to ground
            if abs(self.velocity[1]) < 5:
                #killing birds which settle to ground
                if self.name in {"red", "chuck", "blue"}:
                    self.health = 0
                self.fixed_curr = True
                self.velocity[1] = 0
                self.position[1] = 702 - self.rect_height
        
        #friction with ground
        if self.fixed_curr or self.position[1] >= 702 - self.rect_height:
            if self.velocity[0] > 0:
                self.velocity[0] = max(0, self.velocity[0] - (self.horizontal_friction*time + self.horizontal_friction*abs(self.impulse[1])/(10*self.mass)))
            elif self.velocity[0] < 0:
                self.velocity[0] = min(0, self.velocity[0] + (self.horizontal_friction*time + self.horizontal_friction*abs(self.impulse[1])/(10*self.mass)))

        # collision with walls
        if self.position[0] >= 1536 - self.rect_width:
            self.position[0] = 1536 - self.rect_width
            self.health -= (1+self.restitution)*abs(self.velocity[0])*self.mass
            self.velocity[0] = -self.velocity[0] * self.restitution   
        elif self.position[0] <= 0:
            self.position[0] = 0
            #here vel will be neg so adding will increase health, added -= -()
            self.health -= (1+self.restitution)*abs(self.velocity[0])*self.mass
            self.velocity[0] = -self.velocity[0] * self.restitution

        
        threshold = time*8

        #handling impulse along x axis
        self.velocity[0] += self.impulse[0]*time/self.mass
        # stopping infinite bouncing
        if -threshold < self.velocity[0] < threshold:
            self.velocity[0] = 0
        self.position[0] += self.velocity[0]*time

        if self.fixed_curr:
            self.velocity[1] = 0

        if not self.fixed_curr or self.impulse[1] < -50: # this is meant to be only upwards impulse

            self.impulse[1] += physics_config.gravity*self.mass

            if abs(self.impulse[1]) > 1:
                self.velocity[1] += self.impulse[1]*time/self.mass
            
            if -threshold < self.velocity[1] < threshold:
               self.velocity[1] = 0

            self.position[1] += self.velocity[1]*time
        
        # impulse must be added only once
        self.impulse = [0, 0]        

        self.fixed_prev = self.fixed_curr
        #if somewhere move isn't called ensure to update this manually
        self.image_center = (self.position[0] + self.rect_width/2, self.position[1] + self.rect_height/2)
        self.fixed_curr = False