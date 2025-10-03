import pygame, sys
pygame.font.init()
font = pygame.Font("Media/fonts/angrybirds-regular.ttf", size=60)

def distance(pos1: tuple, pos2: tuple):
    """
    args tuple of both the points
    """
    return ((pos1[0] - pos2[0])**2 + (pos1[1] - pos2[1])**2 )**0.5

def rescale_main_to_virtual(pos: list, main_screen_size, virtual_screen_size):
    """
    reverse of (rescales virtual screen coords to current screen size coords)
    """
    return [pos[0]*virtual_screen_size[0]/main_screen_size[0], pos[1]*virtual_screen_size[1]/main_screen_size[1]]

def get_input(virtual_screen, main_screen, rect):

    input_string = ""
    main_screen_size = main_screen.get_size()
    virtual_screen_size = virtual_screen.get_size()
    while True:
        main_screen_size = main_screen.get_size()

        for event in pygame.event.get():

            if event.type == pygame.KEYDOWN:

                key = pygame.key.name(event.key)
                if event.key == pygame.K_RETURN:
                    if len(input_string) != 0:
                        return input_string
                elif event.key == pygame.K_BACKSPACE:
                    input_string = input_string[:-1]
                elif event.key == pygame.K_ESCAPE:
                    return -1
                elif len(key) == 1 and len(input_string) < 12:
                    input_string = input_string + key

            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        #bliting the name on the screen
        text = font.render(input_string, 1, color=(169, 109, 37))
        text_size = text.get_size()
        text_box = (virtual_screen_size[0]/2 - 200, virtual_screen_size[1]/2 - 20, 400, 60)
        pygame.draw.rect(virtual_screen, (255, 244, 168), text_box)
        # text = pygame.transform.scale(text, (text_size[0]*3/2,text_size[1]*3/2))
        text_pos = (virtual_screen_size[0]/2 - text_size[0]/2, virtual_screen_size[1]/2 - 20)
        virtual_screen.blit(text, text_pos)
        virtual_screen_resized = pygame.transform.scale(virtual_screen, main_screen_size)
        main_screen.blit(virtual_screen_resized, (0, 0))
        pygame.display.update()            

def check_game_end(game, moves):

    if (moves[0] == moves[1]) and moves[0] != 0:
        if len(game.players[0].blocks) == 0 and len(game.players[1].blocks) == 0:
            return "tie"
        elif len(game.players[0].blocks) == 0:
            return game.players[0].name
        elif len(game.players[1].blocks) == 0:
            return game.players[1].name
        else:
            return -1
    else:
        return -1
    
def end_game(game, winner, virtual_screen, main_screen, score = None):
    countdown = 0
    winner_text = pygame.image.load("Media/images/winner.png").convert()
    winner_text.set_colorkey((0, 0, 0))
    winner_text_size = winner_text.get_size()
    tie = pygame.image.load("Media/images/tie.png").convert()
    tie.set_colorkey((0, 0, 0))
    tie = pygame.transform.scale(tie, (tie.get_size()[0]*5/4, tie.get_size()[1]*5/4))
    tie_size = tie.get_size()
    virtual_screen_size = virtual_screen.get_size()
    clock = pygame.time.Clock()

    while True:
        main_screen_size = main_screen.get_size()
        
        if countdown > 10:
            return
        
        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                return

        if winner == "tie":
            virtual_screen.blit(tie, (virtual_screen_size[0]/2 - tie_size[0]/2, virtual_screen_size[1]/2))
        else:
            virtual_screen.blit(winner_text, (virtual_screen_size[0]/2 - winner_text_size[0]/2, virtual_screen_size[1]/2 - 50))
            if score != None:
                winner_name = font.render(f"{winner} - {int(score)}", 1, color=(169, 109, 37))
            else:
                winner_name = font.render(winner, 1, color=(169, 109, 37))
            text_size = winner_name.get_size()
            text_pos = (virtual_screen_size[0]/2 - text_size[0]/2, virtual_screen_size[1]/2 + 30)
            virtual_screen.blit(winner_name, text_pos)


        
        countdown += clock.tick(60)/1000
        virtual_screen_resized = pygame.transform.scale(virtual_screen, main_screen_size)
        main_screen.blit(virtual_screen_resized, (0, 0))
        pygame.display.update()            

def save_score(name, score, level):
    # the file stores top 3 players of each level ie 9 lines
    # first 3 lines are high score of 1st level and so on
    
    highscores = []
    with open("scores.txt", "r") as file:
        line = file.readline().strip("\n")
        while line:
    
            _name, _score = line.split(",")
            highscores.append((_name, int(_score)))
            line = file.readline().strip("\n")

    scores = [highscores[3*level+i] for i in range(3)]
    scores.append((name, score))
    scores = sorted(scores, key=lambda x:x[1], reverse=True)
    for i in range(3):
        highscores[3*level+i] = scores[i]

    with open("scores.txt", "w") as f:
        for i in range(9):
            f.write(f"{highscores[i][0]},{int(highscores[i][1])}\n")
    
def load_score():

    highscores = []
    with open("scores.txt", "r") as file:
        line = file.readline().strip("\n")
        while line:

            _name, _score = line.split(",")
            highscores.append((_name, int(_score)))
            line = file.readline().strip("\n")

    return highscores