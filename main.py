import pygame
from Modules.main_menu import main_menu

pygame.init()
# These are the dimensions of the virtual screen which is used
# throughout the game, making it fixed for all system is essential for
# the game to function properly on all systems
width, height = 1536, 814

main_screen = pygame.display.set_mode((width, height), pygame.RESIZABLE)
pygame.display.set_caption("Angry Birds by Yash Ujjwal")

menu = main_menu(main_screen, width, height)
menu.start()