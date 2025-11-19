"""
Angry Birds Remake - Main Game File
A complete Angry Birds clone with physics, levels, and animations
Run this file to start the game
"""

import pygame
import sys
from game_objects import Bird, Pig, Block, Slingshot
from physics_engine import PhysicsEngine
from level_manager import LevelManager
from ui_manager import UIManager

# Initialize Pygame
pygame.init()

# Game Constants
SCREEN_WIDTH = 1200
SCREEN_HEIGHT = 700
FPS = 60

# Colors
SKY_BLUE = (135, 206, 235)
GROUND_GREEN = (34, 139, 34)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

class Game:
    """Main game class that manages the game loop and state"""
    
    def __init__(self):
        """Initialize game window and core components"""
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Angry Birds Remake")
        self.clock = pygame.time.Clock()
        
        # Game state
        self.running = True
        self.paused = False
        self.game_state = "MENU"  # MENU, PLAYING, LEVEL_SELECT, GAME_OVER, VICTORY
        
        # Core game components
        self.physics_engine = PhysicsEngine()
        self.level_manager = LevelManager()
        self.ui_manager = UIManager(SCREEN_WIDTH, SCREEN_HEIGHT)
        
        # Current level objects
        self.birds = []
        self.pigs = []
        self.blocks = []
        self.slingshot = None
        self.active_bird = None
        self.bird_launched = False
        
        # Ground level
        self.ground_y = SCREEN_HEIGHT - 100
        
        # Level start timer to prevent immediate win/lose checks
        self.level_start_time = 0
        self.level_start_delay = 1.0  # 1 second delay before checking win/lose
        
    def new_game(self, level_num=1):
        """Start a new game at specified level"""
        self.game_state = "PLAYING"
        self.load_level(level_num)
        
    def load_level(self, level_num):
        """Load a specific level"""
        level_data = self.level_manager.get_level(level_num)
        
        # Clear existing objects
        self.birds = []
        self.pigs = []
        self.blocks = []
        self.active_bird = None
        self.bird_launched = False
        
        # Create slingshot
        self.slingshot = Slingshot(150, self.ground_y - 50)
        
        # Create birds for this level
        for i in range(level_data['bird_count']):
            bird = Bird(100 - i * 40, self.ground_y - 20)
            self.birds.append(bird)
        
        # Create pigs from level data
        for pig_data in level_data['pigs']:
            pig = Pig(pig_data['x'], pig_data['y'], pig_data.get('size', 'medium'))
            # Initialize pig velocity to zero to prevent immediate falling
            pig.velocity = [0.0, 0.0]
            pig.on_ground = False  # Don't consider them on ground initially
            
            # Adjust pig position to account for radius (ensure pig sits on top of blocks)
            # Check if pig should be positioned on top of a block
            for block_data in level_data['blocks']:
                block_x = block_data['x']
                block_y = block_data['y']
                block_width = block_data['width']
                block_height = block_data['height']
                
                # Check if pig is horizontally aligned with this block
                if (pig.position[0] >= block_x - pig.radius and 
                    pig.position[0] <= block_x + block_width + pig.radius):
                    # Check if pig should be sitting on top of this block
                    if abs(pig.position[1] - (block_y - pig.radius)) < 50:
                        # Position pig on top of block
                        pig.position[1] = block_y - pig.radius
                        break
            
            self.pigs.append(pig)
        
        # Create blocks from level data
        for block_data in level_data['blocks']:
            block = Block(
                block_data['x'], 
                block_data['y'], 
                block_data['width'], 
                block_data['height'],
                block_data.get('material', 'wood')
            )
            # Initialize block velocity to zero to prevent immediate falling
            block.velocity = [0.0, 0.0]
            block.on_ground = False  # Don't consider them on ground initially
            self.blocks.append(block)
        
        # Set first bird as active
        if self.birds:
            self.active_bird = self.birds[0]
            self.active_bird.position = [self.slingshot.x, self.slingshot.y]
        
        # Reset game state to ensure proper start
        self.game_state = "PLAYING"
        # Set level start time to prevent immediate win/lose checks
        self.level_start_time = pygame.time.get_ticks() / 1000.0
            
    def handle_events(self):
        """Handle all input events"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
                
            # Keyboard events
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    if self.game_state == "PLAYING":
                        self.paused = not self.paused
                    elif self.game_state == "PAUSED":
                        self.paused = False
                        
                if event.key == pygame.K_r and self.game_state == "PLAYING":
                    # Restart level
                    self.load_level(self.level_manager.current_level)
                    
                if event.key == pygame.K_SPACE and self.game_state == "MENU":
                    self.new_game(1)
                    
            # Mouse events for slingshot
            if self.game_state == "PLAYING" and not self.paused:
                if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    if self.active_bird and not self.bird_launched:
                        mouse_pos = pygame.mouse.get_pos()
                        # Check if clicking near slingshot
                        if self.slingshot.is_clicked(mouse_pos):
                            self.slingshot.dragging = True
                            
                elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
                    if self.slingshot.dragging and self.active_bird:
                        # Launch bird
                        self.launch_bird()
                        self.slingshot.dragging = False
                        
            # UI button clicks
            if event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = pygame.mouse.get_pos()
                button_action = self.ui_manager.handle_click(mouse_pos, self.game_state, self.paused)
                
                if button_action == "START":
                    self.new_game(1)
                elif button_action == "RESUME":
                    self.paused = False
                elif button_action == "RESTART":
                    self.load_level(self.level_manager.current_level)
                    self.paused = False
                elif button_action == "MENU":
                    self.game_state = "MENU"
                    self.paused = False
                elif button_action == "NEXT_LEVEL":
                    self.level_manager.next_level()
                    self.load_level(self.level_manager.current_level)
                    self.game_state = "PLAYING"
                elif button_action == "QUIT":
                    self.running = False
                elif button_action and button_action.startswith("LEVEL_"):
                    # Extract level number from action string
                    level_num = int(button_action.split("_")[1])
                    self.new_game(level_num)
                    
    def launch_bird(self):
        """Launch the active bird from slingshot"""
        if self.active_bird and not self.bird_launched:
            # Calculate launch velocity based on drag distance
            dx = self.slingshot.x - self.active_bird.position[0]
            dy = self.slingshot.y - self.active_bird.position[1]
            
            # Apply velocity (increased power for better trajectory)
            power_multiplier = 0.5  # Increased from 0.3 for more power
            self.active_bird.velocity[0] = dx * power_multiplier
            self.active_bird.velocity[1] = dy * power_multiplier
            
            self.active_bird.launched = True
            self.bird_launched = True
            
    def update(self, dt):
        """Update game logic"""
        if self.game_state != "PLAYING" or self.paused:
            return
            
        # Update slingshot drag
        if self.slingshot.dragging and self.active_bird:
            mouse_pos = pygame.mouse.get_pos()
            # Limit drag distance
            max_drag = 100
            dx = mouse_pos[0] - self.slingshot.x
            dy = mouse_pos[1] - self.slingshot.y
            distance = (dx**2 + dy**2)**0.5
            
            if distance > max_drag:
                ratio = max_drag / distance
                dx *= ratio
                dy *= ratio
                
            self.active_bird.position[0] = self.slingshot.x + dx
            self.active_bird.position[1] = self.slingshot.y + dy
            
        # Update physics for all objects
        if self.active_bird and self.active_bird.launched:
            self.physics_engine.update_bird(self.active_bird, dt, self.ground_y)
            
            # Check collisions with blocks
            for block in self.blocks[:]:
                if self.physics_engine.check_collision(self.active_bird, block):
                    block.take_damage(self.active_bird.get_impact_force())
                    self.active_bird.velocity[0] *= 0.5
                    self.active_bird.velocity[1] *= 0.5
                    
                    if block.health <= 0:
                        self.blocks.remove(block)
                        
            # Check collisions with pigs
            for pig in self.pigs[:]:
                if self.physics_engine.check_collision(self.active_bird, pig):
                    pig.take_damage(self.active_bird.get_impact_force())
                    self.active_bird.velocity[0] *= 0.3
                    self.active_bird.velocity[1] *= 0.3
                    
                    if pig.health <= 0:
                        self.pigs.remove(pig)
                        
            # Check if bird is out of bounds or stopped
            if (self.active_bird.position[0] > SCREEN_WIDTH or 
                self.active_bird.position[0] < -50 or
                self.active_bird.position[1] > SCREEN_HEIGHT or
                self.active_bird.is_stopped()):
                
                # Move to next bird
                self.birds.remove(self.active_bird)
                self.active_bird = None
                self.bird_launched = False
                
                if self.birds:
                    self.active_bird = self.birds[0]
                    self.active_bird.position = [self.slingshot.x, self.slingshot.y]
                    
        # Update blocks physics (falling)
        for block in self.blocks:
            self.physics_engine.update_block(block, dt, self.ground_y, self.blocks)
            
        # Check block-to-block collisions to prevent falling through
        for i, block1 in enumerate(self.blocks):
            for block2 in self.blocks[i+1:]:
                if self.physics_engine.check_collision(block1, block2):
                    # Make blocks dynamic if they're hit by a moving block
                    if not block1.static and block2.static:
                        block2.static = False
                    elif not block2.static and block1.static:
                        block1.static = False
                    
                    # Calculate overlap and separation
                    bounds1 = block1.get_bounds()
                    bounds2 = block2.get_bounds()
                    
                    # Calculate overlap in each direction
                    overlap_x = min(bounds1['x'] + bounds1['width'], bounds2['x'] + bounds2['width']) - max(bounds1['x'], bounds2['x'])
                    overlap_y = min(bounds1['y'] + bounds1['height'], bounds2['y'] + bounds2['height']) - max(bounds1['y'], bounds2['y'])
                    
                    # Separate blocks in the direction of least overlap
                    if overlap_x < overlap_y:
                        # Separate horizontally
                        if block1.position[0] < block2.position[0]:
                            block1.position[0] -= overlap_x / 2
                            block2.position[0] += overlap_x / 2
                        else:
                            block1.position[0] += overlap_x / 2
                            block2.position[0] -= overlap_x / 2
                    else:
                        # Separate vertically (stacking)
                        if block1.position[1] < block2.position[1]:
                            # Block1 is on top, Block2 is below
                            block1.position[1] -= overlap_y / 2
                            block2.position[1] += overlap_y / 2
                            block1.velocity[1] = 0
                            block1.on_ground = True
                            block2.velocity[1] = min(block2.velocity[1], 0)  # Stop downward movement
                        else:
                            # Block2 is on top, Block1 is below
                            block1.position[1] += overlap_y / 2
                            block2.position[1] -= overlap_y / 2
                            block2.velocity[1] = 0
                            block2.on_ground = True
                            block1.velocity[1] = min(block1.velocity[1], 0)  # Stop downward movement
            
        # Update pigs physics (falling)
        for pig in self.pigs:
            self.physics_engine.update_pig(pig, dt, self.ground_y, self.blocks)
            
        # Check pig-to-pig collisions to prevent falling through
        for i, pig1 in enumerate(self.pigs):
            for pig2 in self.pigs[i+1:]:
                if self.physics_engine.check_collision(pig1, pig2):
                    # Simple collision resolution - stop both pigs
                    if pig1.velocity[1] > 0:  # Pig1 is falling
                        pig1.velocity[1] = 0
                        pig1.on_ground = True
                    if pig2.velocity[1] > 0:  # Pig2 is falling
                        pig2.velocity[1] = 0
                        pig2.on_ground = True
            
        # Check block-pig collisions
        for pig in self.pigs[:]:
            for block in self.blocks:
                if self.physics_engine.check_collision(pig, block):
                    # Pig takes damage from falling blocks
                    if block.velocity[1] > 5:
                        pig.take_damage(block.velocity[1] * 2)
                        if pig.health <= 0 and pig in self.pigs:
                            self.pigs.remove(pig)
                            break
                            
        # Check win/lose conditions (with delay to prevent immediate termination)
        current_time = pygame.time.get_ticks() / 1000.0
        time_since_start = current_time - self.level_start_time
        
        # Check victory condition (requires delay and bird launch)
        if time_since_start > self.level_start_delay and self.bird_launched and not self.pigs:
            # Level complete!
            self.game_state = "VICTORY"
        
        # Check game over condition (when no birds left)
        if time_since_start > 0.5 and not self.birds and self.active_bird is None:
            # No more birds left - game over (small delay to prevent immediate trigger)
            self.game_state = "GAME_OVER"
        elif time_since_start > 0.5 and not self.birds and self.active_bird:
            # Last bird is active - check if it's done
            if self.active_bird.is_stopped() or \
               (self.active_bird.position[0] > SCREEN_WIDTH or 
                self.active_bird.position[0] < -50 or
                self.active_bird.position[1] > SCREEN_HEIGHT):
                # Last bird has stopped or gone out of bounds
                self.game_state = "GAME_OVER"
            
    def draw(self):
        """Render everything to screen"""
        # Draw sky
        self.screen.fill(SKY_BLUE)
        
        # Draw ground
        pygame.draw.rect(self.screen, GROUND_GREEN, 
                        (0, self.ground_y, SCREEN_WIDTH, SCREEN_HEIGHT - self.ground_y))
        
        if self.game_state == "MENU":
            self.ui_manager.draw_menu(self.screen)
            
        elif self.game_state == "PLAYING":
            # Draw slingshot
            self.slingshot.draw(self.screen)
            
            # Draw slingshot bands if bird is loaded
            if self.active_bird and not self.bird_launched:
                self.slingshot.draw_bands(self.screen, self.active_bird.position)
            
            # Draw trajectory prediction if dragging
            if self.slingshot.dragging and self.active_bird:
                self.draw_trajectory()
            
            # Draw blocks
            for block in self.blocks:
                block.draw(self.screen)
                
            # Draw pigs
            for pig in self.pigs:
                pig.draw(self.screen)
                
            # Draw birds
            for bird in self.birds:
                if bird != self.active_bird:
                    bird.draw(self.screen)
                    
            # Draw active bird last (on top)
            if self.active_bird:
                self.active_bird.draw(self.screen)
                
            # Draw HUD
            self.ui_manager.draw_hud(self.screen, len(self.birds), len(self.pigs), 
                                    self.level_manager.current_level)
            
            # Draw pause menu if paused
            if self.paused:
                self.ui_manager.draw_pause_menu(self.screen)
                
        elif self.game_state == "VICTORY":
            self.ui_manager.draw_victory_screen(self.screen, self.level_manager.current_level)
            
        elif self.game_state == "GAME_OVER":
            self.ui_manager.draw_game_over_screen(self.screen)
            
        pygame.display.flip()
        
    def draw_trajectory(self):
        """Draw predicted trajectory path for bird"""
        if not self.active_bird:
            return
            
        # Calculate initial velocity (match launch power)
        dx = self.slingshot.x - self.active_bird.position[0]
        dy = self.slingshot.y - self.active_bird.position[1]
        power_multiplier = 0.5  # Match launch_bird power
        vx = dx * power_multiplier
        vy = dy * power_multiplier
        
        # Simulate trajectory
        points = []
        x, y = self.active_bird.position[0], self.active_bird.position[1]
        
        for i in range(40):  # More points for longer trajectory
            points.append((int(x), int(y)))
            vx *= 0.99  # Air resistance
            vy += 0.5   # Gravity (simplified, not using dt for prediction)
            x += vx
            y += vy
            
            if y >= self.ground_y or x > SCREEN_WIDTH:
                break
                
        # Draw dots for trajectory
        for point in points[::3]:  # Every 3rd point
            pygame.draw.circle(self.screen, (255, 255, 255), point, 2)
            
    def run(self):
        """Main game loop"""
        while self.running:
            dt = self.clock.tick(FPS) / 1000.0  # Delta time in seconds
            
            self.handle_events()
            self.update(dt)
            self.draw()
            
        pygame.quit()
        sys.exit()

if __name__ == "__main__":
    game = Game()
    game.run()
