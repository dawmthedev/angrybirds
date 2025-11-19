# Quick Reference Guide

## File Structure
```
AngryBirds/
├── main.py              # Main game loop and state management
├── game_objects.py      # Bird, Pig, Block, Slingshot classes
├── physics_engine.py    # Physics calculations and collisions
├── level_manager.py     # Level definitions and progression
├── ui_manager.py        # All UI elements and menus
├── requirements.txt     # Python dependencies
├── run_game.sh         # Quick start script
├── README.md           # Project overview
├── CODE_WALKTHROUGH.md # Detailed code explanation
└── QUICK_REFERENCE.md  # This file
```

## Running the Game

```bash
# Method 1: Direct Python
python3 main.py

# Method 2: Using script
./run_game.sh

# First time setup
pip3 install -r requirements.txt
```

## Class Overview

### Game (main.py)
- **Purpose**: Main controller, manages game loop
- **Key Methods**:
  - `__init__()` - Initialize game
  - `handle_events()` - Process input
  - `update(dt)` - Update game logic
  - `draw()` - Render everything
  - `load_level(num)` - Load specific level

### Bird (game_objects.py)
- **Purpose**: Projectile that player launches
- **Key Properties**:
  - `position` - [x, y] location
  - `velocity` - [vx, vy] speed
  - `launched` - Has been fired
  - `mass` - For physics (5)
- **Key Methods**:
  - `draw(screen)` - Render as red triangle
  - `get_impact_force()` - Calculate damage
  - `is_stopped()` - Check if motion ceased

### Pig (game_objects.py)
- **Purpose**: Target to destroy
- **Key Properties**:
  - `position` - [x, y] location
  - `radius` - Size (15/20/25)
  - `health` - HP (30/50/80)
  - `velocity` - For falling
- **Key Methods**:
  - `draw(screen)` - Render as green circle
  - `take_damage(amount)` - Reduce health
  - `get_bounds()` - Collision box

### Block (game_objects.py)
- **Purpose**: Destructible structure
- **Key Properties**:
  - `position` - [x, y] location
  - `width, height` - Dimensions
  - `material` - wood/stone/ice
  - `health` - Durability
- **Key Methods**:
  - `draw(screen)` - Render as rectangle
  - `take_damage(amount)` - Reduce health

### Slingshot (game_objects.py)
- **Purpose**: Launch mechanism
- **Key Properties**:
  - `x, y` - Position
  - `dragging` - Being pulled
- **Key Methods**:
  - `draw(screen)` - Render structure
  - `draw_bands(screen, bird_pos)` - Elastic bands
  - `is_clicked(mouse_pos)` - Check interaction

### PhysicsEngine (physics_engine.py)
- **Purpose**: Handle all physics
- **Constants**:
  - `gravity = 25.0` - Downward acceleration
  - `air_resistance = 0.99` - Velocity damping
  - `ground_friction = 0.8` - Sliding friction
  - `bounce_damping = 0.4` - Bounce energy loss
- **Key Methods**:
  - `update_bird(bird, dt, ground_y)` - Bird motion
  - `update_block(block, dt, ground_y)` - Block physics
  - `update_pig(pig, dt, ground_y)` - Pig physics
  - `check_collision(obj1, obj2)` - Detect collision

### LevelManager (level_manager.py)
- **Purpose**: Manage levels and progression
- **Properties**:
  - `current_level` - Active level number
  - `max_level = 5` - Total levels
- **Key Methods**:
  - `get_level(num)` - Get level data
  - `next_level()` - Advance to next
  - `create_level_X()` - Level definitions

### UIManager (ui_manager.py)
- **Purpose**: All UI rendering
- **Key Methods**:
  - `draw_menu(screen)` - Main menu
  - `draw_pause_menu(screen)` - Pause overlay
  - `draw_hud(screen, ...)` - Game HUD
  - `draw_victory_screen(screen, level)` - Win screen
  - `draw_game_over_screen(screen)` - Lose screen
  - `handle_click(pos, state, paused)` - Button clicks

## Game States

```
MENU        - Main menu screen
PLAYING     - Active gameplay
PAUSED      - Game paused (overlay)
VICTORY     - Level completed
GAME_OVER   - Level failed
```

## Controls

| Action | Input |
|--------|-------|
| Aim bird | Click & drag near slingshot |
| Launch | Release mouse |
| Pause | ESC |
| Restart level | R |
| Start game | SPACE (from menu) |

## Physics Formulas

### Projectile Motion
```python
velocity[1] += gravity * dt        # Apply gravity
velocity *= air_resistance         # Apply drag
position += velocity               # Update position
```

### Collision Detection (AABB)
```python
overlap_x = (x1 < x2 + w2) and (x1 + w1 > x2)
overlap_y = (y1 < y2 + h2) and (y1 + h1 > y2)
collision = overlap_x and overlap_y
```

### Impact Force
```python
speed = sqrt(vx² + vy²)
force = speed * mass
```

## Material Properties

| Material | Color | Health | Mass |
|----------|-------|--------|------|
| Wood | Brown (139, 69, 19) | 40 | 3 |
| Stone | Gray (128, 128, 128) | 80 | 6 |
| Ice | Light Blue (173, 216, 230) | 20 | 2 |

## Pig Sizes

| Size | Radius | Health |
|------|--------|--------|
| Small | 15 | 30 |
| Medium | 20 | 50 |
| Large | 25 | 80 |

## Common Modifications

### Change Bird Color
```python
# In Bird.__init__() (game_objects.py)
self.color = (255, 0, 0)  # Change RGB values
```

### Adjust Gravity
```python
# In PhysicsEngine.__init__() (physics_engine.py)
self.gravity = 25.0  # Increase = faster fall
```

### Add New Level
```python
# In LevelManager (level_manager.py)
def create_level_6(self):
    return {
        'bird_count': 4,
        'pigs': [{'x': 800, 'y': 500, 'size': 'large'}],
        'blocks': [...]
    }
```

### Modify Launch Power
```python
# In Game.launch_bird() (main.py)
self.active_bird.velocity[0] = dx * 0.3  # Change 0.3
```

## Debugging Commands

### Print Bird Position
```python
# In Game.update() (main.py)
if self.active_bird:
    print(f"Bird: {self.active_bird.position}")
```

### Visualize Collision Boxes
```python
# In Game.draw() (main.py)
for pig in self.pigs:
    bounds = pig.get_bounds()
    pygame.draw.rect(self.screen, (255, 0, 0),
                    (bounds['x'], bounds['y'], 
                     bounds['width'], bounds['height']), 2)
```

### Show FPS
```python
# In Game.draw() (main.py)
fps = self.clock.get_fps()
fps_text = self.ui_manager.small_font.render(
    f"FPS: {fps:.1f}", True, (255, 255, 255))
self.screen.blit(fps_text, (10, 10))
```

## Performance Tips

1. **Limit collision checks**: Only check active objects
2. **Use list slicing**: `for obj in objects[:]` when removing
3. **Cache calculations**: Store sqrt results if used multiple times
4. **Reduce draw calls**: Batch similar objects

## Common Issues & Solutions

### Bird doesn't launch
- Check `slingshot.dragging` is True
- Verify mouse click detection
- Print velocity values

### Objects fall through ground
- Ensure `ground_y` is correct
- Check position clamping in physics
- Verify update order

### Collisions not working
- Print bounding boxes
- Visualize collision areas
- Check object positions

### Game runs slow
- Reduce particle effects (if added)
- Limit number of objects
- Profile with `cProfile`

## Extension Ideas

### Easy
- [ ] Change colors and sizes
- [ ] Add more levels
- [ ] Modify physics constants
- [ ] Add background image

### Medium
- [ ] Sound effects (pygame.mixer)
- [ ] Particle explosions
- [ ] Score system
- [ ] High score saving
- [ ] Different bird types

### Hard
- [ ] Level editor
- [ ] Replay system
- [ ] Network multiplayer
- [ ] Procedural level generation
- [ ] Mobile touch controls

## Useful Pygame Functions

```python
# Drawing
pygame.draw.circle(surface, color, (x, y), radius)
pygame.draw.rect(surface, color, (x, y, w, h))
pygame.draw.polygon(surface, color, points)
pygame.draw.line(surface, color, start, end, width)

# Text
font = pygame.font.Font(None, size)
text = font.render("Hello", True, color)
surface.blit(text, (x, y))

# Events
for event in pygame.event.get():
    if event.type == pygame.QUIT:
    if event.type == pygame.KEYDOWN:
    if event.type == pygame.MOUSEBUTTONDOWN:

# Mouse
pos = pygame.mouse.get_pos()
pressed = pygame.mouse.get_pressed()

# Time
dt = clock.tick(60) / 1000.0  # 60 FPS, dt in seconds
```

## Resources

- [Pygame Documentation](https://www.pygame.org/docs/)
- [Game Programming Patterns](https://gameprogrammingpatterns.com/)
- [Math for Game Developers](https://www.youtube.com/playlist?list=PLW3Zl3wyJwWOpdhYedlD-yCB7WQoHf-My)

---

**Happy Coding!** 🎮🐦
