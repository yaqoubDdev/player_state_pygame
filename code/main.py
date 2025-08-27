from settings import *
from player import Player
from inputHandler import InputHandler
from utils import draw_status_text

def main():
    pygame.init()

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    
    # imports
    player_surf = pygame.image.load(join('images', 'player_white.png')).convert_alpha()
    
    player = Player(player_surf)
    inputHandler = InputHandler()
    

    run = True
    while run:
        screen.fill("#d4d4d4")
        dt = clock.tick() / 1000
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
        inputHandler.update()
        player.update(inputHandler.last_key, dt)
        
        player.draw(screen)
        draw_status_text(screen, inputHandler, player)
    
        pygame.display.update()
    
    pygame.quit()

if __name__ == '__main__':
    main()