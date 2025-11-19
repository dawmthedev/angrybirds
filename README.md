# Angry Birds Pygame Remake

A fully functional Angry Birds clone built with Pygame, featuring physics-based gameplay, multiple levels, and complete UI.

## Features

- **Physics Engine**: Realistic projectile motion, gravity, collisions, and object interactions
- **5 Progressive Levels**: Increasing difficulty with unique structures
- **Multiple Block Types**: Wood, Stone, and Ice with different durability
- **Complete UI**: Main menu, pause menu, victory/game over screens
- **Smooth Animations**: Trajectory prediction, rotating birds, health bars
- **Intuitive Controls**: Click-and-drag slingshot mechanics

## How to Run

### Quick Start (Recommended)
```bash
./run_game.sh
```
This script automatically sets up and activates the virtual environment.

### Manual Setup
```bash
# Setup environment
./setup.sh

# Activate environment
source venv/bin/activate

# Run game
python main.py
```

## Requirements

- Python 3.x
- Pygame 2.6.1

The setup script automatically creates a virtual environment and installs all dependencies. You can also install manually:
```bash
pip install -r requirements.txt
```

## Virtual Environment

The project includes a Python virtual environment for dependency management:

- `venv/` - Virtual environment directory
- `requirements.txt` - Basic dependencies
- `requirements-dev.txt` - Exact versions installed
- `setup.sh` - Easy setup script
- `activate.sh` - Quick environment activation
- `run_game.sh` - Run script with environment management

## Controls

- **Mouse**: Click and drag near slingshot to aim and launch bird
- **ESC**: Pause/Resume game
- **R**: Restart current level
- **SPACE**: Start game from main menu

## Game Structure

The game is organized into clean, reusable classes:

### 1. `main.py` - Game Loop & State Management
- **Game class**: Main game controller
  - Manages game states (MENU, PLAYING, PAUSED, VICTORY, GAME_OVER)
  - Handles input events
  - Updates game logic
  - Renders all elements
  - Controls game flow

### 2. `game_objects.py` - Game Entities
- **Bird class**: The projectile
  - Red triangle shape
  - Velocity and position tracking
  - Impact force calculation
  - Rotation based on movement
  
- **Pig class**: The targets
  - Green circle shape
  - Health system with visual feedback
  - Size variations (small, medium, large)
  - Collision detection
  
- **Block class**: Destructible structures
  - Brown rectangles (wood), gray (stone), light blue (ice)
  - Material-based durability
  - Physics properties (mass, health)
  - Damage visualization
  
- **Slingshot class**: The launcher
  - Drag-and-release mechanics
  - Elastic band rendering
  - Launch power calculation

### 3. `physics_engine.py` - Physics Simulation
- **PhysicsEngine class**: Handles all physics
  - Gravity and projectile motion
  - Air resistance and friction
  - Collision detection (AABB)
  - Impulse-based collision resolution
  - Ground collision and bouncing

### 4. `level_manager.py` - Level Data
- **LevelManager class**: Level progression
  - 5 pre-designed levels
  - Pig placement and sizing
  - Block structures and materials
  - Bird count per level
  - Level advancement

### 5. `ui_manager.py` - User Interface
- **UIManager class**: All UI elements
  - Main menu with instructions
  - Pause menu overlay
  - HUD (birds remaining, pigs remaining, level number)
  - Victory screen with stars
  - Game over screen
  
- **Button class**: Interactive buttons
  - Hover effects
  - Click detection
  - Customizable appearance

## Gameplay Mechanics

### Launching Birds
1. Click and hold near the slingshot
2. Drag backwards to aim (trajectory shown)
3. Release to launch
4. Bird follows realistic physics

### Destroying Structures
- Direct hits damage pigs and blocks
- Falling blocks can crush pigs
- Different materials have different durability:
  - **Ice**: Weakest (20 HP)
  - **Wood**: Medium (40 HP)
  - **Stone**: Strongest (80 HP)

### Winning/Losing
- **Win**: Destroy all pigs with available birds
- **Lose**: Run out of birds before destroying all pigs

## Level Progression

1. **Level 1**: Tutorial - Simple tower with one pig
2. **Level 2**: Two targets with basic structures
3. **Level 3**: Pyramid structure with stone blocks
4. **Level 4**: Castle with multiple rooms
5. **Level 5**: Complex fortress with all block types

## Code Architecture

The game follows object-oriented principles with clear separation of concerns:

- **Modularity**: Each class handles specific functionality
- **Reusability**: Game objects are easily extensible
- **Clean Code**: Well-commented and organized
- **Physics Separation**: Physics engine is independent
- **UI Separation**: All UI code in dedicated module

## Learning Points

This codebase demonstrates:
- Game loop architecture
- Event handling in Pygame
- Object-oriented game design
- Physics simulation basics
- Collision detection algorithms
- State management
- UI/UX implementation
- Level design patterns

## Customization

You can easily modify:
- **Add new levels**: Edit `level_manager.py`
- **Adjust physics**: Modify constants in `physics_engine.py`
- **Change appearance**: Update colors and sizes in `game_objects.py`
- **Add bird types**: Extend the `Bird` class with special abilities
- **New block materials**: Add to material_props in `Block.__init__`

## Future Enhancements

Possible additions:
- Sound effects and music
- Different bird types with special abilities
- Particle effects for explosions
- Score system with high scores
- More levels
- Level editor
- Power-ups

Enjoy the game and happy coding!
