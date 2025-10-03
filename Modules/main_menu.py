import sys
import pygame
from . import utils
from .Level_Selection import level_selector

class main_menu:
    def __init__(self, main_screen, width, height):

        # this is the virtual screen size
        self.width, self.height = width, height

        #virtual screen to be resized later
        self.virtual_screen = pygame.Surface((self.width, self.height))

        #loading background image, same as background in game
        self.background_image = pygame.image.load("Media/images/background1.jpg")
        self.background_image = pygame.transform.scale(self.background_image, (self.width, self.height))

        #loading the play button
        self.play_button = pygame.image.load("Media/images/play_button_130x70.png")
        self.play_button = pygame.transform.scale(self.play_button, (130*5/4, 70*5/4))
        self.play_button_size = self.play_button.get_size()
        self.play_button_pos = (self.width/2 - self.play_button_size[0]/2, self.height/2 - self.play_button_size[1]/2)

        #loading single and multiplayer buttons
        self.buttons = [0, 0]
        self.buttons_pos = [0, 0]
        self.buttons[0] = pygame.image.load("Media/images/single_player_button_good.png")
        self.buttons[0].set_colorkey((0, 0, 0))
        self.buttons[0] = pygame.transform.scale(self.buttons[0], (self.buttons[0].get_size()[0]*4/5, self.buttons[0].get_size()[1]*4/5))
        self.buttons_pos[0] = (self.width/2 - self.buttons[0].get_size()[0]/2, 350)
        
        self.buttons[1] = pygame.image.load("Media/images/multi_player_button_good.png")
        self.buttons[1].set_colorkey((0, 0, 0))
        self.buttons[1] = pygame.transform.scale(self.buttons[1], self.buttons[0].get_size())
        self.buttons_pos[1] = (self.width/2 - self.buttons[1].get_size()[0]/2, 430)


        #loading the name
        self.title = pygame.image.load("Media/images/Name.jpg")
        self.title = pygame.transform.scale(self.title, (323*5/3, 72*5/3))
        self.title_size = self.title.get_size()
        self.title_pos = (self.width/2 - self.title_size[0]/2, 50)

        #setting the main screen
        self.main_screen = main_screen
        self.main_screen_size = main_screen.get_size()

    def start(self):

        while True:
        
            #clearing the screens
            self.main_screen.fill((0, 0, 0))
            self.main_screen_size = self.main_screen.get_size()

            self.virtual_screen.fill((0, 0, 0))

            for event in pygame.event.get():
                if event.type == pygame.QUIT or (event.type ==pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
                    pygame.quit()
                    sys.exit()

                if (event.type == pygame.MOUSEBUTTONDOWN and event.button == 1):
                    mouse_pos = utils.rescale_main_to_virtual(pygame.mouse.get_pos(), self.main_screen_size, (self.width, self.height))

                    for i in range(len(self.buttons)):
                        button_center = (self.buttons[i].get_size()[0]/2 + self.buttons_pos[i][0], self.buttons[i].get_size()[1]/2 + self.buttons_pos[i][1])
                        if abs(mouse_pos[0] - button_center[0]) <= self.buttons[i].get_size()[0]/2 and abs(mouse_pos[1] - button_center[1]) <= self.buttons[i].get_size()[1]/2:
                            self.virtual_screen.blit(self.background_image)
                            self.virtual_screen.blit(self.title, self.title_pos)
                            self.main_screen.blit(pygame.transform.scale(self.virtual_screen, self.main_screen_size))
                            pygame.display.update()

                            self.virtual_screen.blit(self.background_image)
                            self.virtual_screen.blit(self.title, self.title_pos)
                            levels = level_selector(i, self.virtual_screen, self.main_screen)
                            levels.run()
            

            #blitting content onto the virtual screen
            self.virtual_screen.blit(self.background_image)
            self.virtual_screen.blit(self.buttons[0], self.buttons_pos[0])
            self.virtual_screen.blit(self.buttons[1], self.buttons_pos[1])
            # self.virtual_screen.blit(self.play_button, self.play_button_pos)
            self.virtual_screen.blit(self.title, self.title_pos)

            #bliting virtual to main screen
            self.main_screen.blit(pygame.transform.scale(self.virtual_screen, self.main_screen_size))

            pygame.display.update()

