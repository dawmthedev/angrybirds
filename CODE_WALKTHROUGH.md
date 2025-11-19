# Angry Birds Code Walkthrough

This document explains how the game works from a learning perspective, breaking down each component and how they interact.

## Table of Contents
1. [Game Architecture Overview](#game-architecture-overview)
2. [Main Game Loop](#main-game-loop)
3. [Game Objects Deep Dive](#game-objects-deep-dive)
4. [Physics Engine Explained](#physics-engine-explained)
5. [Level System](#level-system)
6. [UI System](#ui-system)
7. [Key Algorithms](#key-algorithms)

---

## Game Architecture Overview

The game follows a **component-based architecture** with clear separation of concerns:

```
main.py (Game Controller)
    ├── game_objects.py (Entities: Bird, Pig, Block, Slingshot)
    ├── physics_engine.py (Physics calculations)
    ├── level_manager.py (Level data and progression)
    └── ui_manager.py (All UI elements)
```

### Why This Structure?

- **Modularity**: Each file has a single responsibility
- **Reusability**: Classes can be used independently
- **Maintainability**: Easy to find and fix bugs
- **Extensibility**: Simple to add new features

---

## Main Game Loop

### The Game Class (`main.py`)

The `Game` class is the heart of the application. It follows the classic game loop pattern:

```
Initialize → Loop (Handle Input → Update → Draw) → Cleanup
```

### Key Methods:

#### `__init__(self)`
Sets up the game window, initializes all managers, and sets initial state.

```python
self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
self.physics_engine = PhysicsEngine()
self.level_manager = LevelManager()
self.ui_manager = UIManager(SCREEN_WIDTH, SCREEN_HEIGHT)
```

**Learning Point**: Composition over inheritance - the Game class *has* a physics engine, level manager, etc., rather than *being* one.

#### `handle_events(self)`
Processes all user input (mouse clicks, keyboard presses).

**Key Concept**: Event-driven programming
- Pygame uses an event queue
- We check each event type and respond accordingly
- Mouse events control the slingshot
- Keyboard events handle pause/restart

#### `update(self, dt)`
Updates game logic based on elapsed time (`dt` = delta time).

**Why Delta Time?**
- Makes game speed independent of frame rate
- If game runs at 30 FPS or 60 FPS, physics behave the same
- Formula: `new_position = old_position + velocity * dt`

**Update Order Matters**:
1. Update slingshot drag position
2. Update bird physics
3. Check bird-object collisions
4. Update block/pig physics
5. Check block-pig collisions
6. Check win/lose conditions

#### `draw(self)`
Renders everything to the screen in the correct order.

**Drawing Order (Painter's Algorithm)**:
1. Background (sky)
2. Ground
3. Slingshot structure
4. Slingshot bands (if bird loaded)
5. Blocks
6. Pigs
7. Birds (active bird last, so it's on top)
8. UI elements (HUD, menus)

**Learning Point**: Objects drawn later appear on top of earlier objects.

---

## Game Objects Deep Dive

### Bird Class (`game_objects.py`)

The bird is the projectile the player launches.

#### Key Properties:
```python
self.position = [x, y]      # Current location
self.velocity = [vx, vy]    # Speed and direction
self.launched = False       # Has it been fired?
self.mass = 5              # For physics calculations
```

#### `draw(self, screen)`
Draws the bird as a triangle that rotates based on velocity.

**Rotation Math**:
```python
self.rotation = math.atan2(self.velocity[1], self.velocity[0])
```
- `atan2` gives angle from velocity vector
- Returns angle in radians
- Used to rotate triangle points

**Point Rotation**:
```python
rx = tx * cos_r - ty * sin_r  # Rotate X
ry = tx * sin_r + ty * cos_r  # Rotate Y
```
This is the standard 2D rotation matrix formula.

#### `get_impact_force(self)`
Calculates damage based on speed.

```python
speed = sqrt(vx² + vy²)  # Pythagorean theorem
force = speed * mass      # F = ma (simplified)
```

### Pig Class

Targets that need to be destroyed.

#### Size System:
```python
size_map = {'small': 15, 'medium': 20, 'large': 25}
health_map = {'small': 30, 'medium': 50, 'large': 80}
```
Larger pigs have more health and bigger collision boxes.

#### Health Bar Rendering:
```python
health_width = (self.health / self.max_health) * bar_width
```
Visual feedback shows damage taken.

### Block Class

Destructible structures with different materials.

#### Material Properties:
```python
material_props = {
    'wood': {'color': (139, 69, 19), 'health': 40, 'mass': 3},
    'stone': {'color': (128, 128, 128), 'health': 80, 'mass': 6},
    'ice': {'color': (173, 216, 230), 'health': 20, 'mass': 2}
}
```

**Design Pattern**: Data-driven design - properties defined in a dictionary, easy to add new materials.

### Slingshot Class

Handles the launching mechanism.

#### `is_clicked(self, mouse_pos)`
Checks if mouse is near slingshot for dragging.

```python
distance = sqrt((mx - x)² + (my - y)²)
return distance < 100
```

**Learning Point**: Circle collision detection - if distance from point to center < radius, it's inside.

---

## Physics Engine Explained

### Core Physics Concepts

#### Gravity
```python
velocity[1] += gravity * dt
```
- Gravity only affects Y velocity (downward)
- Multiplied by `dt` for frame-rate independence
- Value of 25 pixels/second² feels good for this game

#### Air Resistance
```python
velocity[0] *= 0.99
velocity[1] *= 0.99
```
- Each frame, velocity is reduced by 1%
- Prevents objects from moving forever
- Makes motion feel more realistic

#### Ground Collision
```python
if position[1] >= ground_y - size:
    position[1] = ground_y - size  # Stop at ground
    velocity[1] *= -bounce_damping  # Bounce up
    velocity[0] *= ground_friction  # Slow down horizontal
```

**Three-step process**:
1. Detect collision (position check)
2. Resolve position (prevent sinking)
3. Apply response (bounce and friction)

### Collision Detection

#### AABB (Axis-Aligned Bounding Box)
```python
def check_collision(obj1, obj2):
    return (bounds1['x'] < bounds2['x'] + bounds2['width'] and
            bounds1['x'] + bounds1['width'] > bounds2['x'] and
            bounds1['y'] < bounds2['y'] + bounds2['height'] and
            bounds1['y'] + bounds1['height'] > bounds2['y'])
```

**How it works**:
- Each object has a rectangular bounding box
- Check if boxes overlap on both X and Y axes
- Fast and simple for rectangular/circular objects

**Visual**:
```
Box 1: [x1, y1, w1, h1]
Box 2: [x2, y2, w2, h2]

Overlap if:
  x1 < x2 + w2  AND  x1 + w1 > x2  (X overlap)
  y1 < y2 + h2  AND  y1 + h1 > y2  (Y overlap)
```

### Trajectory Prediction

Shows where the bird will go when launched.

```python
def draw_trajectory(self):
    vx = dx * 0.3  # Initial velocity
    vy = dy * 0.3
    
    for i in range(30):  # Simulate 30 steps
        points.append((x, y))
        vx *= 0.99   # Air resistance
        vy += 0.5    # Gravity
        x += vx      # Update position
        y += vy
```

**Learning Point**: This simulates the physics without actually moving the bird - a "what if" calculation.

---

## Level System

### Level Data Structure

Each level is a dictionary with three keys:

```python
{
    'bird_count': 3,           # How many birds player gets
    'pigs': [...],             # List of pig definitions
    'blocks': [...]            # List of block definitions
}
```

### Pig Definition:
```python
{'x': 800, 'y': 500, 'size': 'medium'}
```

### Block Definition:
```python
{'x': 750, 'y': 520, 'width': 20, 'height': 80, 'material': 'wood'}
```

### Level Progression

Levels get harder by:
1. More pigs to destroy
2. Stronger materials (wood → stone)
3. More complex structures
4. Better protected pigs

**Level 1**: Tutorial - simple tower
**Level 5**: Complex fortress with multiple floors

---

## UI System

### Button Class

Reusable button with hover effects.

```python
class Button:
    def __init__(self, x, y, width, height, text, color, text_color)
    def draw(self, screen, font)
    def check_hover(self, mouse_pos)
    def is_clicked(self, mouse_pos)
```

**Design Pattern**: Encapsulation - button handles its own state and rendering.

### Game States

The game uses a state machine:

```
MENU → PLAYING → VICTORY/GAME_OVER → MENU
         ↓
      PAUSED
```

Each state shows different UI:
- **MENU**: Title, start button, instructions
- **PLAYING**: Game world, HUD
- **PAUSED**: Overlay with resume/restart options
- **VICTORY**: Stars, next level button
- **GAME_OVER**: Retry button

### HUD (Heads-Up Display)

Shows real-time game info:
```python
def draw_hud(self, screen, birds_remaining, pigs_remaining, current_level):
```

**Information displayed**:
- Current level number
- Birds remaining
- Pigs remaining
- Control hints

---

## Key Algorithms

### 1. Slingshot Launch Calculation

```python
dx = slingshot.x - bird.position[0]  # How far pulled back
dy = slingshot.y - bird.position[1]

bird.velocity[0] = dx * 0.3  # Convert to velocity
bird.velocity[1] = dy * 0.3
```

**Why multiply by 0.3?**
- Scaling factor for game feel
- Too high = bird flies too fast
- Too low = bird doesn't go far enough
- 0.3 feels right through playtesting

### 2. Drag Limiting

```python
max_drag = 100
distance = sqrt(dx² + dy²)

if distance > max_drag:
    ratio = max_drag / distance
    dx *= ratio
    dy *= ratio
```

**Purpose**: Prevent player from pulling too far back
**Method**: If distance > max, scale down to max while keeping direction

### 3. Bird Stopping Detection

```python
def is_stopped(self):
    speed = sqrt(vx² + vy²)
    return speed < 0.5 and self.launched
```

**Why needed?**
- Bird might roll slowly forever due to floating-point math
- Need to detect "effectively stopped"
- Threshold of 0.5 pixels/frame is imperceptible

### 4. Damage Calculation

```python
# Bird hitting object
damage = bird.get_impact_force()  # speed * mass

# Block falling on pig
if block.velocity[1] > 5:  # Falling fast enough
    damage = block.velocity[1] * 2
```

**Two damage sources**:
1. Direct bird impact (based on bird speed)
2. Falling blocks (based on fall speed)

---

## Learning Exercises

### Beginner:
1. Change bird color to blue
2. Add a 6th level
3. Modify gravity constant to make birds float more

### Intermediate:
1. Add a new block material (glass)
2. Create a score system
3. Add sound effects (pygame.mixer)

### Advanced:
1. Implement different bird types with special abilities
2. Add particle effects for explosions
3. Create a level editor
4. Implement a replay system

---

## Common Patterns Used

### 1. Game Loop Pattern
```
while running:
    handle_input()
    update(dt)
    draw()
```

### 2. Component Pattern
Objects have separate components (position, velocity, health)

### 3. State Machine
Game states control what's shown and what input does

### 4. Object Pool (implicit)
Reusing bird/pig/block objects rather than constantly creating new ones

### 5. Data-Driven Design
Levels, materials, sizes defined in data structures, not hardcoded

---

## Performance Considerations

### Why This Matters:
- Game runs at 60 FPS = 16.67ms per frame
- All update + draw must finish in < 16.67ms

### Optimizations Used:

1. **List Slicing for Safe Removal**
```python
for pig in self.pigs[:]:  # Creates copy
    if pig.health <= 0:
        self.pigs.remove(pig)  # Safe to modify original
```

2. **Early Exit in Collision Detection**
```python
if velocity_along_normal > 0:
    return  # Objects separating, no need to resolve
```

3. **Trajectory Sampling**
```python
for point in points[::3]:  # Every 3rd point
    draw_circle(point)
```
Drawing fewer points is faster and looks fine.

---

## Debugging Tips

### Common Issues:

**Bird doesn't launch:**
- Check `self.bird_launched` flag
- Verify slingshot drag detection
- Print velocity values

**Objects fall through ground:**
- Check ground_y calculation
- Verify position clamping
- Ensure physics update order

**Collisions not detected:**
- Print bounding boxes
- Visualize collision boxes (draw rectangles)
- Check update order

### Debug Drawing:
Add to `draw()` method:
```python
# Draw collision boxes
for pig in self.pigs:
    bounds = pig.get_bounds()
    pygame.draw.rect(screen, (255, 0, 0), 
                    (bounds['x'], bounds['y'], 
                     bounds['width'], bounds['height']), 2)
```

---

## Next Steps

After understanding this code:

1. **Experiment**: Change values, break things, fix them
2. **Extend**: Add new features (sound, particles, new bird types)
3. **Optimize**: Profile the code, find bottlenecks
4. **Refactor**: Improve code structure as you learn better patterns
5. **Create**: Build your own game using these patterns

Remember: The best way to learn is by doing. Modify this code, break it, fix it, and make it your own!
