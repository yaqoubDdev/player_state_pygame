from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from player import Player

STATES = {
    'STANDING_LEFT': 0,
    'STANDING_RIGHT': 1,
    'SITTING_LEFT': 2,
    'SITTING_RIGHT': 3,
    'RUNNING_LEFT': 4,
    'RUNNING_RIGHT': 5,
    'JUMPING_LEFT': 6,
    'JUMPING_RIGHT': 7,
    'FALLING_LEFT': 8,
    'FALLING_RIGHT': 9
    
}

class State:
    def __init__(self, state):
        self.state = state
        

class StandingLeft (State):
    def __init__(self, player: "Player"):
        super().__init__('STANDING_LEFT')
        self.player = player
        
    
    def enter(self):
        self.player.frame_y = 1
        self.player.speed = 0
        self.player.max_frames = 6
    
    def handleInput(self, input):
        if input == 'PRESS right': self.player.set_state(STATES['RUNNING_RIGHT'])
        elif input == 'PRESS left': self.player.set_state(STATES['RUNNING_LEFT'])
        elif input == 'PRESS down': self.player.set_state(STATES['SITTING_LEFT'])
        elif input == 'PRESS up': self.player.set_state(STATES['JUMPING_LEFT'])
        


class StandingRight (State):
    def __init__(self, player: "Player"):
        super().__init__('STANDING_RIGHT')
        self.player = player
        
    
    def enter(self):
        self.player.frame_y = 0
        self.player.speed = 0
        self.player.max_frames = 6
        
        
    
    def handleInput(self, input):
        if input == 'PRESS left': self.player.set_state(STATES['RUNNING_LEFT'])
        elif input == 'PRESS right': self.player.set_state(STATES['RUNNING_RIGHT'])
        elif input == 'PRESS down': self.player.set_state(STATES['SITTING_RIGHT'])
        elif input == 'PRESS up': self.player.set_state(STATES['JUMPING_RIGHT'])
        
        
        


class SittingLeft (State):
    def __init__(self, player: "Player"):
        super().__init__('SITTING_LEFT')
        self.player = player
        
    
    def enter(self):
        self.player.frame_y = 9
        self.player.speed = 0
        self.player.max_frames = 5
        
        
    
    def handleInput(self, input):
        if input == 'PRESS right': self.player.set_state(STATES['SITTING_RIGHT'])
        elif input == 'RELEASE down': self.player.set_state(STATES['STANDING_LEFT'])

class SittingRight (State):
    def __init__(self, player: "Player"):
        super().__init__('SITTING_RIGHT')
        self.player = player
        
    
    def enter(self):
        self.player.frame_y = 8
        self.player.speed = 0
        self.player.max_frames = 5
        
        
    
    def handleInput(self, input):
        if input == 'PRESS left': self.player.set_state(STATES['SITTING_LEFT'])
        elif input == 'RELEASE down': self.player.set_state(STATES['STANDING_RIGHT'])

class RunningLeft (State):
    def __init__(self, player: "Player"):
        super().__init__('RUNNING_LEFT')
        self.player = player
        
    
    def enter(self):
        self.player.frame_y = 7
        self.player.speed = -self.player.max_speed
        self.player.max_frames = 8
        
    
    def handleInput(self, input):
        if input == 'PRESS right': self.player.set_state(STATES['STANDING_RIGHT'])
        if input == 'RELEASE left': self.player.set_state(STATES['STANDING_LEFT'])
        elif input == 'PRESS down': self.player.set_state(STATES['SITTING_LEFT'])

class RunningRight (State):
    def __init__(self, player: "Player"):
        super().__init__('RUNNING_RIGHT')
        self.player = player
        
    
    def enter(self):
        self.player.frame_y = 6
        self.player.speed = self.player.max_speed
        self.player.max_frames = 8
        
        
    
    def handleInput(self, input):
        if input == 'PRESS left': self.player.set_state(STATES['STANDING_LEFT'])
        if input == 'RELEASE right': self.player.set_state(STATES['STANDING_RIGHT'])
        elif input == 'PRESS down': self.player.set_state(STATES['SITTING_RIGHT'])
        

class JumpingLeft (State):
    def __init__(self, player: "Player"):
        super().__init__('JUMPING_LEFT')
        self.player = player
        
    def enter(self):
        self.player.frame_y = 3
        if self.player.on_ground(): self.player.vy = -170
        self.player.speed = -self.player.max_speed * 0.5
        self.player.max_frames = 6
        
        
        
    def handleInput(self, input):
        if input == 'PRESS right': self.player.set_state(STATES['JUMPING_RIGHT'])
        elif self.player.on_ground(): self.player.set_state(STATES['STANDING_LEFT'])
        elif self.player.vy > 0: self.player.set_state(STATES['FALLING_LEFT'])


class JumpingRight (State):
    def __init__(self, player: "Player"):
        super().__init__('JUMPING_RIGHT')
        self.player = player
        
    def enter(self):
        self.player.frame_y = 2
        if self.player.on_ground(): self.player.vy = -170
        self.player.speed = self.player.max_speed * 0.5
        self.player.max_frames = 6
        
        
        
    def handleInput(self, input):
        if input == 'PRESS left': self.player.set_state(STATES['JUMPING_LEFT'])
        elif self.player.on_ground(): self.player.set_state(STATES['STANDING_RIGHT'])
        elif self.player.vy > 0: self.player.set_state(STATES['FALLING_RIGHT'])
        
        

class FallingLeft (State):
    def __init__(self, player: "Player"):
        super().__init__('FALLING_LEFT')
        self.player = player
        
    def enter(self):
        self.player.frame_y = 5
        self.player.max_frames = 6
        
        
        
    def handleInput(self, input):
        if input == 'PRESS right': self.player.set_state(STATES['FALLING_RIGHT'])
        elif self.player.on_ground(): self.player.set_state(STATES['STANDING_LEFT'])


class FallingRight (State):
    def __init__(self, player: "Player"):
        super().__init__('FALLING_RIGHT')
        self.player = player
        
    def enter(self):
        self.player.frame_y = 4
        self.player.max_frames = 6
        
        
        
    def handleInput(self, input):
        if input == 'PRESS left': self.player.set_state(STATES['FALLING_LEFT'])
        elif self.player.on_ground(): self.player.set_state(STATES['STANDING_RIGHT'])
