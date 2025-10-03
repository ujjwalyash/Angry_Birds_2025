import pygame
from .single_player_game import single_player_game
from .double_player_game import double_player_game
from . import Sling, utils
from .birds import Red, Chuck, Blue, Bomb
from .blocks import Ice, Wood, Stone

class level_selector:
    def __init__(self, game_type, virtual_screen, main_screen):
        self.virtual_screen_size = virtual_screen.get_size()
        self.virtual_screen = pygame.Surface(self.virtual_screen_size)
        self.background_image = virtual_screen
        self.main_screen = main_screen

        self.game_type = game_type
        self.total_levels = 3

        #laoding the texts for the levels
        self.level_1_text = pygame.image.load("Media/images/level_1_text.png").convert()
        self.level_1_text.set_colorkey((0, 0, 0))
        self.level_1_text_size = self.level_1_text.get_size()

        self.level_2_text = pygame.image.load("Media/images/level_2_text.png").convert()
        self.level_2_text.set_colorkey((0, 0, 0))
        self.level_2_text_size = self.level_2_text.get_size()

        self.level_3_text = pygame.image.load("Media/images/level_3_text.png").convert()
        self.level_3_text.set_colorkey((0, 0, 0))
        self.level_3_text_size = self.level_3_text.get_size()

        self.select_level = pygame.image.load("Media/images/select_level.png").convert()
        self.select_level.set_colorkey((0, 0, 0))
        self.select_level_size = self.select_level.get_size()

        self.highscores = pygame.image.load("Media/images/highscores.png").convert()
        self.highscores_size = self.highscores.get_size()
        self.highscores = pygame.transform.scale(self.highscores, (self.highscores_size[0]*4/5, self.highscores_size[1]*4/5))
        self.highscores.set_colorkey((0, 0, 0))
        self.highscores_size = self.highscores.get_size()

        self.main_screen_size = self.main_screen.get_size()
        self.virtual_screen.blit(self.background_image, (0, 0))
        self.virtual_screen.blit(self.select_level, (self.virtual_screen_size[0]/2 - self.select_level_size[0]/2, self.virtual_screen_size[1]/2 - 50))
        virtual_screen_resized = pygame.transform.scale(self.virtual_screen, self.main_screen_size)
        self.main_screen.blit(virtual_screen_resized, (0, 0))
        pygame.display.update() 

        # defining the levels
        self.levels = [
            [Stone.object([1350, 667]), Stone.object([1350, 632]), Stone.object([1350, 597]), Stone.object([1350, 562]), Stone.object([1350, 527]), 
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
          ],
            [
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
            ],
            [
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
        ]

        

    def run(self):

        high_scores = utils.load_score()
        font = pygame.Font("Media/fonts/angrybirds-regular.ttf", size=35)
        current_level = 0
        sling = Sling.sling(self.virtual_screen_size, [Red.object([0, 0]), Chuck.object([0, 0]), Bomb.object([0, 0]), Blue.object([0, 0])])

        while True:

            self.main_screen_size = self.main_screen.get_size()
            # added before event loop so the games can get the correct background(without the level text)
            self.virtual_screen.blit(self.background_image, (0, 0))

            for event in pygame.event.get():

                if event.type == pygame.QUIT:
                    return

                if event.type == pygame.KEYDOWN:

                    if event.key == pygame.K_ESCAPE:
                        return
                    
                    #starting game if enter pressed else incrementing the level
                    if event.key == pygame.K_RETURN:
                        if self.game_type == 0:
                            single_playergame = single_player_game(self.main_screen, self.virtual_screen)
                            name, score = single_playergame.run(current_level)
                            #name = -1 indicates the game was exited manually before the winner was decided 
                            if name != -1:
                                utils.save_score(name, score, current_level)
                            return
                            
                        else:
                            double_playergame = double_player_game(self.main_screen, self.virtual_screen)
                            name1, score1, name2, score2 = double_playergame.run(current_level)
                            #name = -1 indicates the game was exited manually before the winner was decided 
                            if name1 != -1:
                                utils.save_score(name1, score1, current_level)
                                utils.save_score(name2, score2, current_level)
                            return
                    else:
                        current_level = (current_level+1)%self.total_levels
                    
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    current_level = (current_level+1)%self.total_levels

            #rendering the level text and the level itself
            match current_level:
                case 0:
                    self.virtual_screen.blit(self.level_1_text, (self.virtual_screen_size[0]/2 - self.level_1_text_size[0]/2, self.virtual_screen_size[1]/2 - 50))
                case 1:
                    self.virtual_screen.blit(self.level_2_text, (self.virtual_screen_size[0]/2 - self.level_2_text_size[0]/2, self.virtual_screen_size[1]/2 - 50))
                case 2:
                    self.virtual_screen.blit(self.level_3_text, (self.virtual_screen_size[0]/2 - self.level_3_text_size[0]/2, self.virtual_screen_size[1]/2 - 50))

            self.virtual_screen.blit(self.highscores, (self.virtual_screen_size[0]/2 - self.highscores_size[0]/2, self.virtual_screen_size[1]/2 + 50))
            for i in range(3):
                if len(high_scores[3*current_level + i][0]) != 0:
                    text = font.render(f"{high_scores[3*current_level + i][0]} {high_scores[3*current_level + i][1]}", 1, color=(169, 109, 37))
                    text_size = text.get_size()
                    self.virtual_screen.blit(text, (self.virtual_screen_size[0]/2 - text_size[0]/2, self.virtual_screen_size[1]/2 + 110 + 40*i))

            for block in self.levels[current_level]:
                block.render(self.virtual_screen)
    
            #drawing the sling
            sling.render(self.virtual_screen, game_status=1)

            virtual_screen_resized = pygame.transform.scale(self.virtual_screen, self.main_screen_size)
            self.main_screen.blit(virtual_screen_resized, (0, 0))
            pygame.display.update() 
            
