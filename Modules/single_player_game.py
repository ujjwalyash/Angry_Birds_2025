import pygame #for packages we write import
import sys
from . import physics_config, Sling, Player, utils#for individual files write from _ import
from .birds import Red, Bomb, Chuck
from .blocks import Ice, Wood, Stone
import copy

class single_player_game:
    def __init__(self, main_screen,  virtual_screen):

        self.clock = pygame.time.Clock()
        self.fps = 240

        #making the virtual screen, to be rescaled later 
        self.virtual_screen = virtual_screen
        self.virtual_screen_size = self.virtual_screen.get_size()
        self.width, self.height = self.virtual_screen.get_size()[0], self.virtual_screen.get_size()[1] 

        #making the main screen
        self.screen = main_screen
        self.screen_size = self.screen.get_size()

        #loading the background image
        self.background = pygame.image.load("Media/images/background1.jpg").convert()
        self.background = pygame.transform.scale(self.background, self.virtual_screen_size)

        #initializing player's birds
        self.birds = [Red.object([0, 0]), Bomb.object([0, 0])]

        

    #game loop
    def run(self, level):
        font = pygame.Font("Media/fonts/angrybirds-regular.ttf", size=40)

        #getting player's name
        enter_p1_name = pygame.image.load("Media/images/enter_p1_name.png")
        enter_p1_name = pygame.transform.scale(enter_p1_name, (enter_p1_name.get_size()[0]*4/5, enter_p1_name.get_size()[1]*4/5))
        prompt_pos = (self.virtual_screen_size[0]/2 - enter_p1_name.get_size()[0]/2, self.virtual_screen_size[1]/2 - enter_p1_name.get_size()[1]/2 - 70)
        self.virtual_screen.blit(enter_p1_name, prompt_pos)
        virtual_screen_resized = pygame.transform.scale(self.virtual_screen, self.screen_size)
        self.screen.blit(virtual_screen_resized, (0, 0))
        pygame.display.update()             
        
        string = utils.get_input(self.virtual_screen, self.screen, (0, 0, 0 ,0))
        if string == -1:
            return -1, 0
        else:
            player1_name = string.upper()

        #adding the name onto the background images itself
        text = font.render("PLAYER - "+player1_name, 1, color=(125, 157, 108))
        self.background.blit(text, (77, 732, text.get_size()[0], text.get_size()[1]))

        #laoding block according to the level
        match level:
            case 0:
                blocks = [Stone.object([1350, 667]), Stone.object([1350, 632]), Stone.object([1350, 597]), Stone.object([1350, 562]), Stone.object([1350, 527]), 
                Stone.object([1350, 492]), Stone.object([1350, 457]), Stone.object([1350, 422]), Ice.object([1350, 317]),
                Wood.object([1350, 387]), Wood.object([1330, 352]), Wood.object([1370, 352]), Wood.object([1350, 247]), Stone.object([1350, 212]),
                Stone.object([1450, 667]), Stone.object([1450, 632]), Stone.object([1450, 597]), Stone.object([1450, 562]), Stone.object([1450, 527]), 
                Stone.object([1450, 492]), Stone.object([1450, 457]), Stone.object([1450, 422]),
                Stone.object([1250, 667]), Stone.object([1250, 632]), Stone.object([1250, 597]), Stone.object([1250, 562]), Stone.object([1250, 527]), 
                Stone.object([1250, 492]), Stone.object([1250, 457]), Stone.object([1250, 422]),
                Wood.object([1270, 387]), Wood.object([1290, 352]), Wood.object([1310, 317]), Wood.object([1330, 282]), 
                Wood.object([1430, 387]), Wood.object([1410, 352]), Wood.object([1390, 317]), Wood.object([1370, 282]),
                Stone.object([1235, 387]), Stone.object([1255, 352]), Stone.object([1275, 317]), Stone.object([1295, 282]), Stone.object([1315, 247]), 
                Stone.object([1465, 387]), Stone.object([1445, 352]), Stone.object([1425, 317]), Stone.object([1405, 282]), Stone.object([1385, 247])
                ]
            case 1:
                blocks = [
                Stone.object([1250, 667]), Stone.object([1250, 632]), Stone.object([1250, 597]),
                Stone.object([1325, 667]), Stone.object([1325, 632]), Stone.object([1325, 597]),
                Stone.object([1400, 667]), Stone.object([1400, 632]), Stone.object([1400, 597]),
                Stone.object([1475, 667]), Stone.object([1475, 632]), Stone.object([1475, 597]),
                Stone.object([1270, 562]), Stone.object([1305, 562]), Stone.object([1345, 562]), Stone.object([1380, 562]), Stone.object([1420, 562]), Stone.object([1455, 562]),
                Wood.object([1288, 527]), Wood.object([1288, 492]), Wood.object([1288, 457]),
                Wood.object([1363, 527]), Wood.object([1363, 492]), Wood.object([1363, 457]),
                Wood.object([1438, 527]), Wood.object([1438, 492]), Wood.object([1438, 457]),
                Wood.object([1303, 422]), Wood.object([1338, 422]), Wood.object([1378, 422]), Wood.object([1413, 422]),
                Ice.object([1321, 387]), Ice.object([1321, 352]), Ice.object([1321, 317]),
                Ice.object([1395, 387]), Ice.object([1395, 352]), Ice.object([1395, 317]),
                Ice.object([1336, 282]), Ice.object([1371, 282]),
                Ice.object([1353, 247])
            ]
            case 2:
                blocks = [
                Stone.object([1250, 667]), Stone.object([1250, 632]), Stone.object([1250, 597]),
                Wood.object([1325, 667]), Wood.object([1325, 632]), Wood.object([1325, 597]),
                Wood.object([1400, 667]), Wood.object([1400, 632]), Wood.object([1400, 597]),
                Stone.object([1475, 667]), Stone.object([1475, 632]), Stone.object([1475, 597]),
                Stone.object([1270, 562]), Wood.object([1305, 562]), Wood.object([1345, 562]), Wood.object([1380, 562]), Wood.object([1420, 562]), Stone.object([1455, 562]),
                Stone.object([1288, 527]), Stone.object([1288, 492]), Stone.object([1288, 457]),
                Ice.object([1363, 527]), Ice.object([1363, 492]), Ice.object([1363, 457]),
                Stone.object([1438, 527]), Stone.object([1438, 492]), Stone.object([1438, 457]),
                Stone.object([1303, 422]), Ice.object([1338, 422]), Ice.object([1378, 422]), Stone.object([1413, 422]),
                Stone.object([1321, 387]), Stone.object([1321, 352]), Stone.object([1321, 317]),
                Stone.object([1395, 387]), Stone.object([1395, 352]), Stone.object([1395, 317]),
                Stone.object([1336, 282]), Stone.object([1371, 282]),
                Stone.object([1353, 247])
            ]
                
        self.player1 = Player.player(self.birds, blocks, self.virtual_screen_size, self.fps, position="left", name=player1_name)

        moves = 0
        while True:
            #clearing the actual and virtual screen
            self.screen.fill((0, 0, 0))
            self.virtual_screen.fill((0, 0, 0))
            self.screen_size = self.screen.get_size()

            # time passed since last frame in seconds, used for physics calculation
            # helps keeps the motion real time consistent
            time = self.clock.tick(self.fps)/1000
            #low framerate impairs collisions since movemovement becomes more discrete
            #if games appears to be slow its beacause of the machine not the code
            time = min(10/1000, time)

            for event in pygame.event.get():

                if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE): 
                    return -1, 0

                if event.type == pygame.MOUSEBUTTONDOWN:
                   
                   if event.button == 1:

                    # checking if left clicked on a bird 
                    for i in range(len(self.player1.sling.birds)):
                        bird = self.player1.sling.birds[i]
                        mouse_pos = utils.rescale_main_to_virtual(pygame.mouse.get_pos(), self.screen_size, self.virtual_screen_size)
                        if utils.distance(mouse_pos, bird.physics_entity.image_center) < 40:
                            self.player1.sling.activate(i)
                            break

                if event.type == pygame.MOUSEBUTTONUP:
                    if event.button == 1 and self.player1.sling.active:
                        self.player1.sling.active = False
                        self.player1.launch()  
                        moves += 1

                if event.type == pygame.KEYDOWN and event.key == pygame.K_a:
                    if len(self.player1.deck) != 0:
                        self.player1.deck[-1].power_up()
            
            # checking for collisions and calculating impulses on each obejct with a select group of other objects
            n_objects = len(self.player1.deck)
            i = 0
            while i < n_objects:
                self.player1.deck[i].handle_collisions([self.player1.deck[j] for j in range(n_objects) if j != i], time)
                self.player1.deck[i].handle_collisions(self.player1.blocks, time)
                i += 1
            n_objects = len(self.player1.blocks)
            i = 0
            while i < n_objects:
                self.player1.blocks[i].handle_collisions([self.player1.blocks[j] for j in range(n_objects) if j != i], time)
                self.player1.blocks[i].handle_collisions(self.player1.deck, time)
                i += 1            

            # update includes moving the objects and managing the sling if it is activated
            self.player1.update(self.screen_size, self.virtual_screen_size, time)

            #drawing the backgound image
            self.virtual_screen.blit(self.background, (0, 0))

            #rendering particles
            self.player1.render_particles(self.virtual_screen)

            #drawing player1's assets
            #render sling at last ie on top
            # render blocks renders all the birds which were previously launched too
            self.player1.render_blocks(self.virtual_screen, game_status=0)
            self.player1.render_sling(self.virtual_screen, game_status=1)

            #checking game end
            if len(self.player1.blocks) == 0:
                utils.end_game(self, self.player1.name, self.virtual_screen, self.screen, 100000/moves)
                return self.player1.name, 100000/moves

            #drawing virtual screen on the actual screen
            virtual_screen_resized = pygame.transform.scale(self.virtual_screen, self.screen_size)
            self.screen.blit(virtual_screen_resized, (0, 0))

            pygame.display.update()