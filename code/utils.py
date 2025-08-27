from settings import *

def draw_status_text(screen, input, player):
    font = pygame.font.Font(join('images', 'Oxanium-Bold.ttf'), 16)
    last_input = font.render(f'Last input: {input.last_key}', True, 'black')
    last_input_rect = last_input.get_frect(topleft = (10, 20))
    screen.blit(last_input, last_input_rect)
    
    player_state = font.render(f'Active state: {player.current_state.state}', True, 'black')
    player_state_rect = player_state.get_frect(topleft = (10, 50))
    screen.blit(player_state, player_state_rect)
    