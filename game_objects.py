"""
Game Objects Module
Contains all game entity classes: Bird, Pig, Block, and Slingshot
Each class handles its own rendering and state management
"""

import pygame
import math

class Bird:
    """
    Bird class - The projectile that player launches
    Represented as a red triangle
    """
    
    def __init__(self, x, y):
        """Initialize bird at position (x, y)"""
        self.position = [float(x), float(y)]
        self.velocity = [0.0, 0.0]
        self.size = 20
        self.color = (255, 0, 0)  # Red
        self.launched = False
        self.rotation = 0
        
        # Physics properties
        self.mass = 5
        self.last_velocity = [0.0, 0.0]
        
    def draw(self, screen):
        """Draw bird as a red triangle"""
        x, y = int(self.position[0]), int(self.position[1])
        
        # Calculate rotation based on velocity
        if self.launched and (self.velocity[0] != 0 or self.velocity[1] != 0):
            self.rotation = math.atan2(self.velocity[1], self.velocity[0])
        
        # Triangle points (pointing right initially)
        points = [
            (x + self.size, y),           # Tip
            (x - self.size, y - self.size//2),  # Top back
            (x - self.size, y + self.size//2)   # Bottom back
        ]
        
        # Rotate points
        if self.rotation != 0:
            cos_r = math.cos(self.rotation)
            sin_r = math.sin(self.rotation)
            rotated_points = []
            for px, py in points:
                # Translate to origin
                tx = px - x
                ty = py - y
                # Rotate
                rx = tx * cos_r - ty * sin_r
                ry = tx * sin_r + ty * cos_r
                # Translate back
                rotated_points.append((x + rx, y + ry))
            points = rotated_points
        
        pygame.draw.polygon(screen, self.color, points)
        
        # Draw eye
        eye_x = x + self.size // 2
        eye_y = y - self.size // 4
        pygame.draw.circle(screen, (255, 255, 255), (int(eye_x), int(eye_y)), 3)
        pygame.draw.circle(screen, (0, 0, 0), (int(eye_x), int(eye_y)), 2)
        
    def get_impact_force(self):
        """Calculate impact force based on velocity"""
        speed = math.sqrt(self.velocity[0]**2 + self.velocity[1]**2)
        return speed * self.mass
        
    def is_stopped(self):
        """Check if bird has stopped moving"""
        speed = math.sqrt(self.velocity[0]**2 + self.velocity[1]**2)
        return speed < 0.5 and self.launched
        
    def get_bounds(self):
        """Return bounding box for collision detection"""
        return {
            'x': self.position[0] - self.size,
            'y': self.position[1] - self.size,
            'width': self.size * 2,
            'height': self.size * 2
        }


class Pig:
    """
    Pig class - The targets to destroy
    Represented as green circles
    """
    
    def __init__(self, x, y, size='medium'):
        """Initialize pig at position with specified size"""
        self.position = [float(x), float(y)]
        self.velocity = [0.0, 0.0]
        
        # Size variations
        size_map = {
            'small': 15,
            'medium': 20,
            'large': 25
        }
        self.radius = size_map.get(size, 20)
        self.color = (0, 200, 0)  # Green
        
        # Health based on size
        health_map = {
            'small': 30,
            'medium': 50,
            'large': 80
        }
        self.health = health_map.get(size, 50)
        self.max_health = self.health
        
        # Physics
        self.mass = self.radius / 2
        self.on_ground = False
        self.static = True  # Pigs start as static until hit
        
    def draw(self, screen):
        """Draw pig as a green circle with features"""
        x, y = int(self.position[0]), int(self.position[1])
        
        # Main body
        pygame.draw.circle(screen, self.color, (x, y), self.radius)
        
        # Outline
        pygame.draw.circle(screen, (0, 150, 0), (x, y), self.radius, 2)
        
        # Eyes
        eye_offset = self.radius // 3
        pygame.draw.circle(screen, (255, 255, 255), (x - eye_offset, y - eye_offset), 4)
        pygame.draw.circle(screen, (255, 255, 255), (x + eye_offset, y - eye_offset), 4)
        pygame.draw.circle(screen, (0, 0, 0), (x - eye_offset, y - eye_offset), 2)
        pygame.draw.circle(screen, (0, 0, 0), (x + eye_offset, y - eye_offset), 2)
        
        # Snout
        pygame.draw.circle(screen, (0, 180, 0), (x, y + eye_offset), self.radius // 3)
        
        # Health bar
        if self.health < self.max_health:
            bar_width = self.radius * 2
            bar_height = 4
            bar_x = x - self.radius
            bar_y = y - self.radius - 10
            
            # Background
            pygame.draw.rect(screen, (255, 0, 0), (bar_x, bar_y, bar_width, bar_height))
            # Health
            health_width = (self.health / self.max_health) * bar_width
            pygame.draw.rect(screen, (0, 255, 0), (bar_x, bar_y, health_width, bar_height))
            
    def take_damage(self, damage):
        """Apply damage to pig"""
        self.health -= damage
        if self.health < 0:
            self.health = 0
        # Pig becomes dynamic when hit
        self.static = False
            
    def get_bounds(self):
        """Return bounding box for collision detection"""
        return {
            'x': self.position[0] - self.radius,
            'y': self.position[1] - self.radius,
            'width': self.radius * 2,
            'height': self.radius * 2
        }


class Block:
    """
    Block class - Structural elements that can be destroyed
    Represented as brown rectangles
    """
    
    def __init__(self, x, y, width, height, material='wood'):
        """Initialize block with position and dimensions"""
        self.position = [float(x), float(y)]
        self.width = width
        self.height = height
        self.velocity = [0.0, 0.0]
        
        # Material properties
        material_props = {
            'wood': {'color': (139, 69, 19), 'health': 40, 'mass': 3},
            'stone': {'color': (128, 128, 128), 'health': 80, 'mass': 6},
            'ice': {'color': (173, 216, 230), 'health': 20, 'mass': 2}
        }
        
        props = material_props.get(material, material_props['wood'])
        self.color = props['color']
        self.health = props['health']
        self.max_health = self.health
        self.mass = props['mass']
        self.material = material
        
        # Physics
        self.on_ground = False
        self.rotation = 0
        self.static = True  # Blocks start as static until hit
        
    def draw(self, screen):
        """Draw block as a rectangle"""
        x, y = int(self.position[0]), int(self.position[1])
        
        # Main rectangle
        rect = pygame.Rect(x, y, self.width, self.height)
        pygame.draw.rect(screen, self.color, rect)
        
        # Border for depth
        border_color = tuple(max(0, c - 30) for c in self.color)
        pygame.draw.rect(screen, border_color, rect, 2)
        
        # Wood grain effect for wood blocks
        if self.material == 'wood':
            for i in range(3):
                line_y = y + (self.height // 4) * (i + 1)
                pygame.draw.line(screen, border_color, 
                               (x + 5, line_y), (x + self.width - 5, line_y), 1)
        
        # Health bar for damaged blocks
        if self.health < self.max_health:
            bar_width = self.width
            bar_height = 4
            bar_x = x
            bar_y = y - 8
            
            # Background
            pygame.draw.rect(screen, (255, 0, 0), (bar_x, bar_y, bar_width, bar_height))
            # Health
            health_width = (self.health / self.max_health) * bar_width
            pygame.draw.rect(screen, (0, 255, 0), (bar_x, bar_y, health_width, bar_height))
            
    def take_damage(self, damage):
        """Apply damage to block"""
        self.health -= damage
        if self.health < 0:
            self.health = 0
        # Block becomes dynamic when hit
        self.static = False
            
    def get_bounds(self):
        """Return bounding box for collision detection"""
        return {
            'x': self.position[0],
            'y': self.position[1],
            'width': self.width,
            'height': self.height
        }


class Slingshot:
    """
    Slingshot class - The launcher for birds
    Handles dragging and launching mechanics
    """
    
    def __init__(self, x, y):
        """Initialize slingshot at position"""
        self.x = x
        self.y = y
        self.width = 20
        self.height = 80
        self.color = (101, 67, 33)  # Brown
        self.band_color = (50, 50, 50)  # Dark gray
        self.dragging = False
        
    def draw(self, screen):
        """Draw slingshot structure"""
        # Left post
        left_rect = pygame.Rect(self.x - 25, self.y - self.height, 10, self.height)
        pygame.draw.rect(screen, self.color, left_rect)
        
        # Right post
        right_rect = pygame.Rect(self.x + 15, self.y - self.height, 10, self.height)
        pygame.draw.rect(screen, self.color, right_rect)
        
        # Top connector
        pygame.draw.line(screen, self.color, 
                        (self.x - 25, self.y - self.height),
                        (self.x + 25, self.y - self.height), 8)
        
    def is_clicked(self, mouse_pos):
        """Check if mouse click is near slingshot"""
        mx, my = mouse_pos
        distance = math.sqrt((mx - self.x)**2 + (my - self.y)**2)
        return distance < 100
        
    def draw_bands(self, screen, bird_pos):
        """Draw elastic bands when bird is pulled back"""
        if bird_pos:
            bx, by = int(bird_pos[0]), int(bird_pos[1])
            # Left band
            pygame.draw.line(screen, self.band_color, 
                           (self.x - 20, self.y - self.height + 10), (bx, by), 4)
            # Right band
            pygame.draw.line(screen, self.band_color, 
                           (self.x + 20, self.y - self.height + 10), (bx, by), 4)
