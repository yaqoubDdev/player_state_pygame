from settings import *

class InputHandler:
    def __init__(self):
        self.last_key = ''
        
    def update(self):
        down_keys = pygame.key.get_just_pressed()
        up_keys = pygame.key.get_just_released()
        
        # if down_keys:
        #     print(down_keys[0])
        
        if down_keys[pygame.K_a]:
            self.last_key = 'PRESS left'
        if down_keys[pygame.K_d]:
            self.last_key = 'PRESS right'
        if down_keys[pygame.K_s]:
            self.last_key = 'PRESS down'
        if down_keys[pygame.K_w]:
            self.last_key = 'PRESS up'
            
        if up_keys[pygame.K_a]:
            self.last_key = 'RELEASE left'
        if up_keys[pygame.K_d]:
            self.last_key = 'RELEASE right'
        if up_keys[pygame.K_s]:
            self.last_key = 'RELEASE down'
        if up_keys[pygame.K_w]:
            self.last_key = 'RELEASE up'
        
       