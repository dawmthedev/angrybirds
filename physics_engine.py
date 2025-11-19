"""
Physics Engine Module
Handles all physics calculations including:
- Gravity and projectile motion
- Collision detection
- Object interactions
"""

import math

class PhysicsEngine:
    """
    Physics engine for realistic object movement and collisions
    Uses simple Newtonian physics with gravity and air resistance
    """
    
    def __init__(self):
        """Initialize physics constants"""
        self.gravity = 20.0  # Reduced from 25.0 for better trajectory
        self.air_resistance = 0.99  # Velocity multiplier per frame
        self.ground_friction = 0.8  # Friction when sliding on ground
        self.bounce_damping = 0.4  # Energy loss on bounce
        
    def update_bird(self, bird, dt, ground_y):
        """
        Update bird physics (projectile motion)
        
        Args:
            bird: Bird object to update
            dt: Delta time in seconds
            ground_y: Y coordinate of ground level
        """
        if not bird.launched:
            return
            
        # Store last velocity for impact calculations
        bird.last_velocity = bird.velocity.copy()
        
        # Apply gravity
        bird.velocity[1] += self.gravity * dt
        
        # Apply air resistance
        bird.velocity[0] *= self.air_resistance
        bird.velocity[1] *= self.air_resistance
        
        # Update position
        bird.position[0] += bird.velocity[0]
        bird.position[1] += bird.velocity[1]
        
        # Ground collision
        if bird.position[1] >= ground_y - bird.size:
            bird.position[1] = ground_y - bird.size
            bird.velocity[1] *= -self.bounce_damping  # Bounce
            bird.velocity[0] *= self.ground_friction  # Friction
            
            # Stop if moving too slowly
            if abs(bird.velocity[1]) < 2:
                bird.velocity[1] = 0
                
    def update_block(self, block, dt, ground_y, all_blocks):
        """
        Update block physics (falling and settling)
        
        Args:
            block: Block object to update
            dt: Delta time in seconds
            ground_y: Y coordinate of ground level
            all_blocks: List of all blocks for support checking
        """
        # Skip physics for static blocks that have support
        if block.static:
            # Check if block has support below
            has_support = False
            
            # Check ground support
            if block.position[1] + block.height >= ground_y - 5:
                has_support = True
            else:
                # Check support from other blocks
                for other_block in all_blocks:
                    if other_block != block and other_block.health > 0:
                        # Check if other block is directly below and touching
                        if (other_block.position[1] > block.position[1] and
                            abs(other_block.position[1] - (block.position[1] + block.height)) < 5 and
                            # Check horizontal overlap
                            not (block.position[0] + block.width <= other_block.position[0] or
                                 block.position[0] >= other_block.position[0] + other_block.width)):
                            has_support = True
                            break
            
            # If no support, make block dynamic
            if not has_support:
                block.static = False
            return
            
        # Physics for dynamic blocks
        # Check if block is on ground
        if block.position[1] + block.height >= ground_y:
            block.position[1] = ground_y - block.height
            block.velocity[1] = 0
            block.velocity[0] *= self.ground_friction
            block.on_ground = True
        else:
            # Apply gravity if in air
            block.velocity[1] += self.gravity * dt
            block.on_ground = False
            
        # Apply air resistance
        block.velocity[0] *= self.air_resistance
        
        # Update position
        block.position[0] += block.velocity[0]
        block.position[1] += block.velocity[1]
        
        # Stop if moving very slowly on ground
        if block.on_ground and abs(block.velocity[0]) < 0.5:
            block.velocity[0] = 0
            
    def update_pig(self, pig, dt, ground_y, all_blocks=None):
        """
        Update pig physics (falling and settling)
        
        Args:
            pig: Pig object to update
            dt: Delta time in seconds
            ground_y: Y coordinate of ground level
            all_blocks: List of all blocks for support checking
        """
        # Skip physics for static pigs
        if pig.static:
            # Static pigs don't move unless hit
            # They only become dynamic when take_damage() is called
            return
        
        # Check if pig is on ground
        if pig.position[1] + pig.radius >= ground_y:
            pig.position[1] = ground_y - pig.radius
            pig.velocity[1] = 0
            pig.velocity[0] *= self.ground_friction
            pig.on_ground = True
        else:
            # Apply gravity if in air
            pig.velocity[1] += self.gravity * dt
            pig.on_ground = False
            
        # Apply air resistance
        pig.velocity[0] *= self.air_resistance
        
        # Update position
        pig.position[0] += pig.velocity[0]
        pig.position[1] += pig.velocity[1]
        
        # Stop if moving very slowly on ground
        if pig.on_ground and abs(pig.velocity[0]) < 0.5:
            pig.velocity[0] = 0
            
    def check_collision(self, obj1, obj2):
        """
        Check if two objects are colliding using bounding boxes
        
        Args:
            obj1: First game object
            obj2: Second game object
            
        Returns:
            bool: True if objects are colliding
        """
        bounds1 = obj1.get_bounds()
        bounds2 = obj2.get_bounds()
        
        # AABB (Axis-Aligned Bounding Box) collision detection
        return (bounds1['x'] < bounds2['x'] + bounds2['width'] and
                bounds1['x'] + bounds1['width'] > bounds2['x'] and
                bounds1['y'] < bounds2['y'] + bounds2['height'] and
                bounds1['y'] + bounds1['height'] > bounds2['y'])
                
    def resolve_collision(self, obj1, obj2):
        """
        Resolve collision between two objects
        Applies impulse forces based on mass and velocity
        
        Args:
            obj1: First game object (usually the moving object)
            obj2: Second game object (usually the static object)
        """
        # Calculate collision normal (simplified)
        dx = obj2.position[0] - obj1.position[0]
        dy = obj2.position[1] - obj1.position[1]
        distance = math.sqrt(dx**2 + dy**2)
        
        if distance == 0:
            return
            
        # Normalize
        nx = dx / distance
        ny = dy / distance
        
        # Relative velocity
        dvx = obj1.velocity[0] - obj2.velocity[0]
        dvy = obj1.velocity[1] - obj2.velocity[1]
        
        # Velocity along normal
        velocity_along_normal = dvx * nx + dvy * ny
        
        # Don't resolve if objects are separating
        if velocity_along_normal > 0:
            return
            
        # Calculate impulse
        restitution = 0.5  # Bounciness
        impulse = -(1 + restitution) * velocity_along_normal
        impulse /= (1 / obj1.mass + 1 / obj2.mass)
        
        # Apply impulse
        impulse_x = impulse * nx
        impulse_y = impulse * ny
        
        obj1.velocity[0] -= impulse_x / obj1.mass
        obj1.velocity[1] -= impulse_y / obj1.mass
        obj2.velocity[0] += impulse_x / obj2.mass
        obj2.velocity[1] += impulse_y / obj2.mass
        
    def calculate_distance(self, pos1, pos2):
        """
        Calculate Euclidean distance between two positions
        
        Args:
            pos1: First position [x, y]
            pos2: Second position [x, y]
            
        Returns:
            float: Distance between positions
        """
        dx = pos2[0] - pos1[0]
        dy = pos2[1] - pos1[1]
        return math.sqrt(dx**2 + dy**2)
