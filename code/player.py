from settings import *
from state import (
    StandingLeft, StandingRight, 
    SittingLeft, SittingRight, 
    RunningLeft, RunningRight, 
    JumpingLeft, JumpingRight,
    FallingLeft, FallingRight
)

class Player:
    def __init__(self, surf):
        self.game_width = SCREEN_WIDTH
        self.game_height = SCREEN_HEIGHT
        
        # state setup
        self.states = [
            StandingLeft(self), 
            StandingRight(self),
            SittingLeft(self),
            SittingRight(self),
            RunningLeft(self),
            RunningRight(self),
            JumpingLeft(self),
            JumpingRight(self),
            FallingLeft(self),
            FallingRight(self)
        ]
        self.current_state = self.states[1]
        
        # image setup
        self.image = surf
        self.width = 200
        self.height = 181.83
        
        # rect setup
        self.rect = pygame.FRect(0, 0, self.width, self.height)
        self.rect.centerx = self.game_width / 2
        self.rect.bottom = self.game_height
        self.vy = 0
        self.weight = 1.2
        self.speed = 0
        self.max_speed = 850
        
        # animation setup
        self.frame_x = 0
        self.frame_y = 0
        self.current_frame_x = 0
        self.max_frames = 5
        self.fps = 14
        
        # state
        self.current_state.enter()
        
        
    def animate(self, dt):
        if self.current_frame_x < self.max_frames: self.current_frame_x += self.fps * dt
        else: self.current_frame_x = 0
        self.frame_x = int(self.current_frame_x)
        
    
    def draw(self, screen: pygame.Surface):
        screen.blit(self.image, self.rect, (self.frame_x * self.width, self.frame_y * self.height, self.width, self.height))
        
    def update(self, input, dt):
        self.current_state.handleInput(input)
        
        
        # horizontal movement
        self.rect.x += self.speed * dt
        if self.rect.left <= 0: self.rect.left = 0
        elif self.rect.right >= SCREEN_WIDTH: self.rect.right = SCREEN_WIDTH
        
        # vertical movement
        self.rect.y += self.vy * dt * 15
        if not self.on_ground():
            self.vy += self.weight
        else:
            self.vy = 0
            
        if int(self.rect.bottom) > SCREEN_HEIGHT: self.rect.bottom = SCREEN_HEIGHT
        # if self.rect.y > SCREEN_HEIGHT: self.rect.y = SCREEN_HEIGHT - self.rect.height
        self.animate(dt)
            
        
        
    def set_state(self, state):
        self.current_state = self.states[state]
        self.current_state.enter()
        
    def on_ground(self):
        return self.rect.bottom >= SCREEN_HEIGHT
    
