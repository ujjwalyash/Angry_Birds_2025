import pygame #for packages we write import
import sys
from . import physics_config, Sling, Player, utils#for individual files write from _ import
from .birds import Red, Bomb, Chuck, Blue
from .blocks import Ice, Wood, Stone
import copy

class double_player_game:
    def __init__(self, main_screen,  virtual_screen):

        self.clock = pygame.time.Clock()
        self.fps = 240

        #making the virtual screen, to be rescaled later 
        self.virtual_screen = virtual_screen
        self.virtual_screen_size = self.virtual_screen.get_size()
        self.width, self.height = self.virtual_screen_size[0], self.virtual_screen_size[1]

        #making the main screen
        self.screen = main_screen
        self.screen_size = self.screen.get_size()

        #loading the background image
        self.background = pygame.image.load("Media/images/background1.jpg").convert()
        self.background = pygame.transform.scale(self.background, self.virtual_screen_size)

        #loading the "game ends in" text
        self.game_ends_in = pygame.image.load("Media/images/game_ends_in.png").convert()
        self.game_ends_in = pygame.transform.scale(self.game_ends_in, (self.game_ends_in.get_size()[0]*2/3, self.game_ends_in.get_size()[1]*2/3))
        self.game_ends_in_size = self.game_ends_in.get_size()
        self.game_ends_in.set_colorkey((0, 0, 0))

    #game loop
    def run(self, level):
        # loading the font
        font = pygame.Font("Media/fonts/angrybirds-regular.ttf", size=40)

        birds_player_1 = [Red.object([0, 0]), Bomb.object([0, 0])]
        birds_player_2 = [Red.object([0, 0]), Bomb.object([0, 0])]

        #getting both player's name
        enter_p1_name = pygame.image.load("Media/images/enter_p1_name.png")
        enter_p1_name = pygame.transform.scale(enter_p1_name, (enter_p1_name.get_size()[0]*4/5, enter_p1_name.get_size()[1]*4/5))
        prompt_pos = (self.virtual_screen_size[0]/2 - enter_p1_name.get_size()[0]/2, self.virtual_screen_size[1]/2 - enter_p1_name.get_size()[1]/2 - 70)
        self.virtual_screen.blit(enter_p1_name, prompt_pos)
        virtual_screen_resized = pygame.transform.scale(self.virtual_screen, self.screen_size)
        self.screen.blit(virtual_screen_resized, (0, 0))
        pygame.display.update()             
        
        string = utils.get_input(self.virtual_screen, self.screen, (0, 0, 0 ,0))
        if string == -1:
            return -1, 0, -1, 0
        else:
            player1_name = string.upper()

        #adding the name onto the background images itself
        text = font.render("PLAYER1 - "+player1_name, 1, color=(125, 157, 108))
        self.background.blit(text, (27, 732, text.get_size()[0], text.get_size()[1]))
        
        #rendering player 1's sling and his blocks
        blocks_player_1 = []
        player_1 = Player.player(birds_player_1, blocks_player_1, self.virtual_screen_size, self.fps, position="left", name=player1_name)
        player_1.render_sling(self.virtual_screen, game_status=0)

        match level:
            case 0:
                blocks_player_2 = [Stone.object([1350, 667]), Stone.object([1350, 632]), Stone.object([1350, 597]), Stone.object([1350, 562]), Stone.object([1350, 527]), 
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
                blocks_player_2 = [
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
                blocks_player_2 = [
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

        #mirroring the positions of the blocks
        for block in blocks_player_2:
            block.physics_entity.position[0] = self.virtual_screen_size[0] - block.physics_entity.position[0] - block.width
        
        player_2 = Player.player(birds_player_2, blocks_player_2, self.virtual_screen_size, self.fps, position="right", name="")
        player_2.render_blocks(self.virtual_screen, game_status=0)
       
       # getting the second name
        enter_p2_name = pygame.image.load("Media/images/enter_p2_name.png")
        enter_p2_name = pygame.transform.scale(enter_p2_name, (enter_p2_name.get_size()[0]*4/5, enter_p2_name.get_size()[1]*4/5))
        prompt_pos = (self.virtual_screen_size[0]/2 - enter_p2_name.get_size()[0]/2, self.virtual_screen_size[1]/2 - enter_p2_name.get_size()[1]/2 - 70)
        self.virtual_screen.blit(enter_p2_name, prompt_pos)
        virtual_screen_resized = pygame.transform.scale(self.virtual_screen, self.screen_size)
        self.screen.blit(virtual_screen_resized, (0, 0))
        pygame.display.update()             
        
        string = utils.get_input(self.virtual_screen, self.screen, (0, 0, 0 ,0))
        if string == -1:
            return -1, 0, -1, 0
        else:
            player_2.name = string.upper()

        #adding the name onto the background images itself
        text = font.render("PLAYER2 - "+player_2.name, 1, color=(125, 157, 108))
        self.background.blit(text, (self.width - text.get_size()[0] - 27 , 732, text.get_size()[0], text.get_size()[1]))

        self.players = [player_1, player_2]
        

        match level:
            case 0:
                player_1.blocks = [Stone.object([1350, 667]), Stone.object([1350, 632]), Stone.object([1350, 597]), Stone.object([1350, 562]), Stone.object([1350, 527]), 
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
                player_1.blocks = [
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
                player_1.blocks = [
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
        

        """
        Game starts now
        """

        # 1 means some player taking his turn
        # 0 means idle
        game_status = 0
        #the player whose turn is next/currently in progress
        active_player = 0
        font = pygame.Font("Media/fonts/angrybirds-regular.ttf", size=25)
        moves = [0, 0]
        countdown = 0
        
        while True:
            #clearing the actual and virtual screen
            self.screen.fill((0, 0, 0))
            self.virtual_screen.fill((0, 0, 0))
            self.screen_size = self.screen.get_size()

            # time passed since last frame in seconds, used for physics calculation
            # helps keeps the motion real time consistent
            time = self.clock.tick(self.fps)/1000
            #low framerate impairs collisions since movement becomes more discrete
            #if games appears to be slow its beacause of the machine not the code
            time = min(10/1000, time)
            
            for event in pygame.event.get():

                if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
                    return -1, 0, -1, 0
                
                if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE and countdown == 0:
                    game_status = 1-game_status

                if event.type == pygame.MOUSEBUTTONDOWN:
                   
                   if event.button == 1:

                    if game_status == 1:
                        #check if left click at correct position to activate sling
                        #checking which bird was clicked
                        for i in range(len(self.players[active_player].sling.birds)):
                            bird = self.players[active_player].sling.birds[i]
                            mouse_pos = utils.rescale_main_to_virtual(pygame.mouse.get_pos(), self.screen_size, self.virtual_screen_size)
                            if utils.distance(mouse_pos, bird.physics_entity.image_center) < 40:
                                self.players[active_player].sling.activate(i)
                                break

                if event.type == pygame.MOUSEBUTTONUP:
                    if event.button == 1 and self.players[active_player].sling.active:
                        self.players[active_player].sling.active = False
                        self.players[active_player].launch()
                        moves[active_player] += 1
                        game_status = 0
                        active_player = 1-active_player


                if event.type == pygame.KEYDOWN and event.key == pygame.K_a:
                    if len(self.players[1-active_player].deck) != 0:
                        #after launching the active player switces
                        self.players[1-active_player].deck[-1].power_up()
            
            # checking for collisions and calculating impulses on each obejct with a select group of other objects

            #collision for player_1's birds with player_2's blocks(the class player 1 has player 2's blocks)
            n_objects = len(self.players[0].deck)
            i = 0
            while i < n_objects:
                self.players[0].deck[i].handle_collisions(self.players[0].blocks, time)
                self.players[0].deck[i].handle_collisions([self.players[0].deck[j] for j in range(n_objects) if j != i], time)
                i += 1

            n_objects = len(self.players[0].blocks)
            i = 0
            while i < n_objects:
                self.players[0].blocks[i].handle_collisions(self.players[0].deck, time)
                self.players[0].blocks[i].handle_collisions([self.players[0].blocks[j] for j in range(n_objects) if j != i], time)
                i += 1

            #collision for player_2's birds with player_1's blocks
            n_objects = len(self.players[1].deck)
            i = 0
            while i < n_objects:
                self.players[1].deck[i].handle_collisions(self.players[1].blocks, time)
                self.players[1].deck[i].handle_collisions([self.players[1].deck[j] for j in range(n_objects) if j != i], time)
                i += 1

            n_objects = len(self.players[1].blocks)
            i = 0
            while i < n_objects:
                self.players[1].blocks[i].handle_collisions(self.players[1].deck, time)
                self.players[1].blocks[i].handle_collisions([self.players[1].blocks[j] for j in range(n_objects) if j != i], time)
                i += 1

            # update includes moving the objects and managing the sling if it is activated
            self.players[active_player].update(self.screen_size, self.virtual_screen_size, time)
            self.players[1 - active_player].update(self.screen_size, self.virtual_screen_size, time)

            #drawing the backgound image
            self.virtual_screen.blit(self.background, (0, 0))

            #printing instructions at bottom
            text = font.render(f"{self.players[active_player].name}'S TURN", 1, color=(125, 157, 108))
            text_2 = font.render(f"PRESS SPACEBAR TO CONTINUE", 1, color=(125, 157, 108))
            self.virtual_screen.blit(text, (self.width/2 - text.get_size()[0]/2, 727, text.get_size()[0], text.get_size()[1]))
            self.virtual_screen.blit(text_2, (self.width/2 - text_2.get_size()[0]/2, 757, text_2.get_size()[0], text_2.get_size()[1]))

            #rendering particles
            if game_status == 1:
                self.players[active_player].render_particles(self.virtual_screen)
            else:
                self.players[1-active_player].render_particles(self.virtual_screen)
            
            #renders blocks player 1/2 is supposed to destory and the birds which have been launched by him if game status is 0
            self.players[active_player].render_blocks(self.virtual_screen, game_status=0)
            #hiding blocks on the inactive player's side if game_status == 1
            self.players[1-active_player].render_blocks(self.virtual_screen, game_status)
            
            #will render the sling for both status
            #render birds if game status is 1
            self.players[active_player].render_sling(self.virtual_screen, game_status)
            self.players[1-active_player].render_sling(self.virtual_screen, game_status=0)

            # -1 == game still running
            # else gives name of the winner
            winner = utils.check_game_end(self, moves)
            if winner == "tie":
                utils.end_game(self, winner, self.virtual_screen, self.screen)
                return player_1.name, 100000/moves[0], player_2.name, 100000/moves[1]
            
            elif winner != -1:
                #ends game and displays winner
                if winner == self.players[0].name:
                    # 10 seconds
                    if countdown > 7:                        
                        utils.end_game(self, winner, self.virtual_screen, self.screen)
                        return player_1.name, 100000/moves[0], player_2.name, 100000/moves[1]
                    
                    #starting countdown
                    countdown += time
                    font = pygame.Font("Media/fonts/angrybirds-regular.ttf", size=50)
                    self.virtual_screen.blit(self.game_ends_in, (self.width/2 - self.game_ends_in_size[0]/2 - 20, self.height/2))
                    count_text = font.render(f" {7-int(countdown)}", 1, color=(169, 109, 37))
                    self.virtual_screen.blit(count_text, (self.width/2 + self.game_ends_in_size[0]/2 - 20, self.height/2 - 5))
                    font = pygame.Font("Media/fonts/angrybirds-regular.ttf", size=25)

                    
                else:
                    utils.end_game(self, winner, self.virtual_screen, self.screen)
                    return player_1.name, 100000/moves[0], player_2.name, 100000/moves[1]
            
            #drawing virtual screen on the actual screen
            virtual_screen_resized = pygame.transform.scale(self.virtual_screen, self.screen_size)
            self.screen.blit(virtual_screen_resized, (0, 0))
            pygame.display.update()