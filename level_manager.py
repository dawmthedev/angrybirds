"""
Level Manager Module
Manages level data and progression
Contains level definitions with pig and block placements
"""

class LevelManager:
    """
    Manages game levels and progression
    Each level defines bird count, pig positions, and block structures
    """
    
    def __init__(self):
        """Initialize levels data"""
        self.current_level = 1
        self.max_level = 10
        
        # Define all levels
        self.levels = {
            1: self.create_level_1(),
            2: self.create_level_2(),
            3: self.create_level_3(),
            4: self.create_level_4(),
            5: self.create_level_5(),
            6: self.create_level_6(),
            7: self.create_level_7(),
            8: self.create_level_8(),
            9: self.create_level_9(),
            10: self.create_level_10()
        }
        
    def get_level(self, level_num):
        """
        Get level data for specified level number
        
        Args:
            level_num: Level number to retrieve
            
        Returns:
            dict: Level data with birds, pigs, and blocks
        """
        self.current_level = level_num
        return self.levels.get(level_num, self.levels[1])
        
    def next_level(self):
        """Advance to next level"""
        if self.current_level < self.max_level:
            self.current_level += 1
        return self.current_level
        
    def create_level_1(self):
        """
        Level 1 - Tutorial level
        Simple structure with one pig
        """
        return {
            'bird_count': 3,
            'pigs': [
                {'x': 800, 'y': 500, 'size': 'medium'}
            ],
            'blocks': [
                # Simple tower
                {'x': 750, 'y': 520, 'width': 20, 'height': 80, 'material': 'wood'},
                {'x': 830, 'y': 520, 'width': 20, 'height': 80, 'material': 'wood'},
                {'x': 750, 'y': 440, 'width': 100, 'height': 20, 'material': 'wood'}
            ]
        }
        
    def create_level_2(self):
        """
        Level 2 - Two pigs with basic structure
        Introduces multiple targets
        """
        return {
            'bird_count': 3,
            'pigs': [
                {'x': 700, 'y': 500, 'size': 'small'},
                {'x': 850, 'y': 500, 'size': 'medium'}
            ],
            'blocks': [
                # Left tower
                {'x': 670, 'y': 520, 'width': 20, 'height': 80, 'material': 'wood'},
                {'x': 710, 'y': 520, 'width': 20, 'height': 80, 'material': 'wood'},
                {'x': 670, 'y': 440, 'width': 60, 'height': 20, 'material': 'wood'},
                
                # Right tower
                {'x': 820, 'y': 520, 'width': 20, 'height': 80, 'material': 'wood'},
                {'x': 880, 'y': 520, 'width': 20, 'height': 80, 'material': 'wood'},
                {'x': 820, 'y': 440, 'width': 80, 'height': 20, 'material': 'wood'}
            ]
        }
        
    def create_level_3(self):
        """
        Level 3 - Pyramid structure
        Introduces stone blocks
        """
        return {
            'bird_count': 4,
            'pigs': [
                {'x': 750, 'y': 480, 'size': 'medium'},
                {'x': 850, 'y': 480, 'size': 'medium'},
                {'x': 800, 'y': 380, 'size': 'small'}
            ],
            'blocks': [
                # Base layer
                {'x': 700, 'y': 500, 'width': 80, 'height': 20, 'material': 'stone'},
                {'x': 820, 'y': 500, 'width': 80, 'height': 20, 'material': 'stone'},
                
                # Second layer
                {'x': 720, 'y': 420, 'width': 20, 'height': 60, 'material': 'wood'},
                {'x': 780, 'y': 420, 'width': 20, 'height': 60, 'material': 'wood'},
                {'x': 840, 'y': 420, 'width': 20, 'height': 60, 'material': 'wood'},
                
                # Top layer
                {'x': 740, 'y': 400, 'width': 80, 'height': 20, 'material': 'wood'}
            ]
        }
        
    def create_level_4(self):
        """
        Level 4 - Castle structure
        Multiple rooms with pigs
        """
        return {
            'bird_count': 4,
            'pigs': [
                {'x': 680, 'y': 460, 'size': 'small'},
                {'x': 800, 'y': 460, 'size': 'medium'},
                {'x': 920, 'y': 460, 'size': 'small'},
                {'x': 800, 'y': 340, 'size': 'large'}
            ],
            'blocks': [
                # Left wall
                {'x': 650, 'y': 480, 'width': 20, 'height': 120, 'material': 'stone'},
                
                # Middle walls
                {'x': 770, 'y': 480, 'width': 20, 'height': 120, 'material': 'stone'},
                {'x': 830, 'y': 480, 'width': 20, 'height': 120, 'material': 'stone'},
                
                # Right wall
                {'x': 950, 'y': 480, 'width': 20, 'height': 120, 'material': 'stone'},
                
                # Floor segments
                {'x': 670, 'y': 480, 'width': 100, 'height': 20, 'material': 'wood'},
                {'x': 850, 'y': 480, 'width': 100, 'height': 20, 'material': 'wood'},
                
                # Roof
                {'x': 650, 'y': 360, 'width': 320, 'height': 20, 'material': 'wood'},
                
                # Support pillars
                {'x': 720, 'y': 380, 'width': 20, 'height': 100, 'material': 'wood'},
                {'x': 880, 'y': 380, 'width': 20, 'height': 100, 'material': 'wood'}
            ]
        }
        
    def create_level_5(self):
        """
        Level 5 - Complex fortress
        Final challenge with ice blocks
        """
        return {
            'bird_count': 5,
            'pigs': [
                {'x': 700, 'y': 520, 'size': 'medium'},
                {'x': 800, 'y': 520, 'size': 'large'},
                {'x': 900, 'y': 520, 'size': 'medium'},
                {'x': 750, 'y': 400, 'size': 'small'},
                {'x': 850, 'y': 400, 'size': 'small'},
                {'x': 800, 'y': 280, 'size': 'large'}
            ],
            'blocks': [
                # Foundation
                {'x': 650, 'y': 540, 'width': 300, 'height': 20, 'material': 'stone'},
                
                # First floor walls
                {'x': 650, 'y': 440, 'width': 20, 'height': 100, 'material': 'stone'},
                {'x': 730, 'y': 440, 'width': 20, 'height': 100, 'material': 'ice'},
                {'x': 870, 'y': 440, 'width': 20, 'height': 100, 'material': 'ice'},
                {'x': 930, 'y': 440, 'width': 20, 'height': 100, 'material': 'stone'},
                
                # First floor ceiling
                {'x': 650, 'y': 420, 'width': 300, 'height': 20, 'material': 'wood'},
                
                # Second floor walls
                {'x': 700, 'y': 320, 'width': 20, 'height': 100, 'material': 'wood'},
                {'x': 880, 'y': 320, 'width': 20, 'height': 100, 'material': 'wood'},
                
                # Second floor ceiling
                {'x': 700, 'y': 300, 'width': 200, 'height': 20, 'material': 'ice'},
                
                # Tower
                {'x': 780, 'y': 200, 'width': 20, 'height': 100, 'material': 'wood'},
                {'x': 820, 'y': 200, 'width': 20, 'height': 100, 'material': 'wood'},
                {'x': 780, 'y': 180, 'width': 60, 'height': 20, 'material': 'wood'},
                
                # Horizontal supports
                {'x': 670, 'y': 480, 'width': 60, 'height': 15, 'material': 'wood'},
                {'x': 890, 'y': 480, 'width': 60, 'height': 15, 'material': 'wood'},
                {'x': 720, 'y': 360, 'width': 60, 'height': 15, 'material': 'ice'},
                {'x': 840, 'y': 360, 'width': 60, 'height': 15, 'material': 'ice'}
            ]
        }
        
    def create_level_6(self):
        """
        Level 6 - Bridge structure
        Introduces hanging platforms
        """
        return {
            'bird_count': 4,
            'pigs': [
                {'x': 650, 'y': 500, 'size': 'medium'},
                {'x': 750, 'y': 500, 'size': 'medium'},
                {'x': 850, 'y': 500, 'size': 'medium'},
                {'x': 950, 'y': 500, 'size': 'large'}
            ],
            'blocks': [
                # Support pillars
                {'x': 600, 'y': 520, 'width': 20, 'height': 100, 'material': 'stone'},
                {'x': 700, 'y': 520, 'width': 20, 'height': 100, 'material': 'stone'},
                {'x': 800, 'y': 520, 'width': 20, 'height': 100, 'material': 'stone'},
                {'x': 900, 'y': 520, 'width': 20, 'height': 100, 'material': 'stone'},
                {'x': 1000, 'y': 520, 'width': 20, 'height': 100, 'material': 'stone'},
                
                # Bridge deck
                {'x': 600, 'y': 480, 'width': 420, 'height': 20, 'material': 'wood'},
                
                # Railings
                {'x': 650, 'y': 440, 'width': 20, 'height': 40, 'material': 'wood'},
                {'x': 750, 'y': 440, 'width': 20, 'height': 40, 'material': 'wood'},
                {'x': 850, 'y': 440, 'width': 20, 'height': 40, 'material': 'wood'},
                {'x': 950, 'y': 440, 'width': 20, 'height': 40, 'material': 'wood'},
                
                # Top platform
                {'x': 700, 'y': 400, 'width': 200, 'height': 20, 'material': 'stone'},
                {'x': 750, 'y': 360, 'width': 20, 'height': 40, 'material': 'wood'},
                {'x': 850, 'y': 360, 'width': 20, 'height': 40, 'material': 'wood'}
            ]
        }
        
    def create_level_7(self):
        """
        Level 7 - Tower defense
        Tall towers with ice blocks
        """
        return {
            'bird_count': 5,
            'pigs': [
                {'x': 700, 'y': 500, 'size': 'small'},
                {'x': 800, 'y': 500, 'size': 'medium'},
                {'x': 900, 'y': 500, 'size': 'small'},
                {'x': 800, 'y': 300, 'size': 'large'},
                {'x': 800, 'y': 150, 'size': 'medium'}
            ],
            'blocks': [
                # Tower 1
                {'x': 650, 'y': 540, 'width': 80, 'height': 20, 'material': 'stone'},
                {'x': 660, 'y': 480, 'width': 20, 'height': 60, 'material': 'wood'},
                {'x': 700, 'y': 480, 'width': 20, 'height': 60, 'material': 'ice'},
                {'x': 660, 'y': 420, 'width': 60, 'height': 20, 'material': 'wood'},
                
                # Tower 2 (center)
                {'x': 750, 'y': 540, 'width': 100, 'height': 20, 'material': 'stone'},
                {'x': 760, 'y': 480, 'width': 20, 'height': 60, 'material': 'stone'},
                {'x': 820, 'y': 480, 'width': 20, 'height': 60, 'material': 'stone'},
                {'x': 760, 'y': 420, 'width': 80, 'height': 20, 'material': 'wood'},
                {'x': 770, 'y': 360, 'width': 20, 'height': 60, 'material': 'ice'},
                {'x': 810, 'y': 360, 'width': 20, 'height': 60, 'material': 'ice'},
                {'x': 770, 'y': 300, 'width': 60, 'height': 20, 'material': 'ice'},
                {'x': 780, 'y': 240, 'width': 20, 'height': 60, 'material': 'wood'},
                {'x': 820, 'y': 240, 'width': 20, 'height': 60, 'material': 'wood'},
                {'x': 780, 'y': 180, 'width': 60, 'height': 20, 'material': 'wood'},
                
                # Tower 3
                {'x': 870, 'y': 540, 'width': 80, 'height': 20, 'material': 'stone'},
                {'x': 880, 'y': 480, 'width': 20, 'height': 60, 'material': 'ice'},
                {'x': 920, 'y': 480, 'width': 20, 'height': 60, 'material': 'wood'},
                {'x': 880, 'y': 420, 'width': 60, 'height': 20, 'material': 'wood'}
            ]
        }
        
    def create_level_8(self):
        """
        Level 8 - Castle walls
        Defensive structure with multiple layers
        """
        return {
            'bird_count': 6,
            'pigs': [
                {'x': 700, 'y': 500, 'size': 'medium'},
                {'x': 800, 'y': 500, 'size': 'large'},
                {'x': 900, 'y': 500, 'size': 'medium'},
                {'x': 750, 'y': 400, 'size': 'small'},
                {'x': 850, 'y': 400, 'size': 'small'},
                {'x': 800, 'y': 280, 'size': 'medium'}
            ],
            'blocks': [
                # Outer wall
                {'x': 600, 'y': 540, 'width': 400, 'height': 20, 'material': 'stone'},
                {'x': 600, 'y': 440, 'width': 20, 'height': 100, 'material': 'stone'},
                {'x': 980, 'y': 440, 'width': 20, 'height': 100, 'material': 'stone'},
                
                # Inner wall
                {'x': 650, 'y': 480, 'width': 300, 'height': 20, 'material': 'wood'},
                {'x': 650, 'y': 380, 'width': 20, 'height': 100, 'material': 'wood'},
                {'x': 930, 'y': 380, 'width': 20, 'height': 100, 'material': 'wood'},
                
                # Central structure
                {'x': 700, 'y': 420, 'width': 200, 'height': 20, 'material': 'stone'},
                {'x': 720, 'y': 320, 'width': 20, 'height': 100, 'material': 'ice'},
                {'x': 860, 'y': 320, 'width': 20, 'height': 100, 'material': 'ice'},
                {'x': 720, 'y': 280, 'width': 160, 'height': 20, 'material': 'wood'},
                
                # Top tower
                {'x': 770, 'y': 240, 'width': 20, 'height': 40, 'material': 'wood'},
                {'x': 810, 'y': 240, 'width': 20, 'height': 40, 'material': 'wood'},
                {'x': 770, 'y': 200, 'width': 60, 'height': 20, 'material': 'ice'},
                
                # Defensive platforms
                {'x': 680, 'y': 460, 'width': 40, 'height': 15, 'material': 'wood'},
                {'x': 880, 'y': 460, 'width': 40, 'height': 15, 'material': 'wood'}
            ]
        }
        
    def create_level_9(self):
        """
        Level 9 - Ice palace
        Fragile ice structure with strategic weak points
        """
        return {
            'bird_count': 4,
            'pigs': [
                {'x': 750, 'y': 500, 'size': 'large'},
                {'x': 850, 'y': 500, 'size': 'large'},
                {'x': 800, 'y': 350, 'size': 'medium'},
                {'x': 800, 'y': 200, 'size': 'small'}
            ],
            'blocks': [
                # Ice foundation
                {'x': 650, 'y': 540, 'width': 300, 'height': 20, 'material': 'ice'},
                
                # Ice pillars
                {'x': 680, 'y': 480, 'width': 20, 'height': 60, 'material': 'ice'},
                {'x': 760, 'y': 480, 'width': 20, 'height': 60, 'material': 'ice'},
                {'x': 840, 'y': 480, 'width': 20, 'height': 60, 'material': 'ice'},
                {'x': 920, 'y': 480, 'width': 20, 'height': 60, 'material': 'ice'},
                
                # Ice platform
                {'x': 680, 'y': 420, 'width': 260, 'height': 20, 'material': 'ice'},
                
                # Second level
                {'x': 720, 'y': 360, 'width': 20, 'height': 60, 'material': 'ice'},
                {'x': 860, 'y': 360, 'width': 20, 'height': 60, 'material': 'ice'},
                {'x': 720, 'y': 300, 'width': 160, 'height': 20, 'material': 'ice'},
                
                # Third level
                {'x': 760, 'y': 240, 'width': 20, 'height': 60, 'material': 'wood'},
                {'x': 820, 'y': 240, 'width': 20, 'height': 60, 'material': 'wood'},
                {'x': 760, 'y': 180, 'width': 80, 'height': 20, 'material': 'wood'},
                
                # Decorative ice blocks
                {'x': 700, 'y': 400, 'width': 15, 'height': 15, 'material': 'ice'},
                {'x': 900, 'y': 400, 'width': 15, 'height': 15, 'material': 'ice'},
                {'x': 800, 'y': 280, 'width': 15, 'height': 15, 'material': 'ice'}
            ]
        }
        
    def create_level_10(self):
        """
        Level 10 - Final fortress
        Ultimate challenge with mixed materials
        """
        return {
            'bird_count': 7,
            'pigs': [
                {'x': 700, 'y': 500, 'size': 'medium'},
                {'x': 800, 'y': 500, 'size': 'large'},
                {'x': 900, 'y': 500, 'size': 'medium'},
                {'x': 750, 'y': 380, 'size': 'small'},
                {'x': 850, 'y': 380, 'size': 'small'},
                {'x': 800, 'y': 260, 'size': 'large'},
                {'x': 800, 'y': 140, 'size': 'medium'}
            ],
            'blocks': [
                # Massive foundation
                {'x': 600, 'y': 560, 'width': 400, 'height': 20, 'material': 'stone'},
                
                # Outer walls
                {'x': 600, 'y': 460, 'width': 20, 'height': 100, 'material': 'stone'},
                {'x': 980, 'y': 460, 'width': 20, 'height': 100, 'material': 'stone'},
                
                # First floor
                {'x': 650, 'y': 500, 'width': 300, 'height': 20, 'material': 'wood'},
                {'x': 680, 'y': 440, 'width': 20, 'height': 60, 'material': 'ice'},
                {'x': 760, 'y': 440, 'width': 20, 'height': 60, 'material': 'stone'},
                {'x': 840, 'y': 440, 'width': 20, 'height': 60, 'material': 'stone'},
                {'x': 920, 'y': 440, 'width': 20, 'height': 60, 'material': 'ice'},
                
                # Second floor
                {'x': 650, 'y': 400, 'width': 300, 'height': 20, 'material': 'stone'},
                {'x': 700, 'y': 340, 'width': 20, 'height': 60, 'material': 'wood'},
                {'x': 900, 'y': 340, 'width': 20, 'height': 60, 'material': 'wood'},
                {'x': 700, 'y': 280, 'width': 200, 'height': 20, 'material': 'wood'},
                
                # Third floor
                {'x': 730, 'y': 220, 'width': 20, 'height': 60, 'material': 'ice'},
                {'x': 870, 'y': 220, 'width': 20, 'height': 60, 'material': 'ice'},
                {'x': 730, 'y': 160, 'width': 140, 'height': 20, 'material': 'ice'},
                
                # Top tower
                {'x': 770, 'y': 120, 'width': 20, 'height': 40, 'material': 'wood'},
                {'x': 830, 'y': 120, 'width': 20, 'height': 40, 'material': 'wood'},
                {'x': 770, 'y': 80, 'width': 80, 'height': 20, 'material': 'stone'},
                
                # Strategic weak points
                {'x': 750, 'y': 460, 'width': 15, 'height': 15, 'material': 'ice'},
                {'x': 850, 'y': 460, 'width': 15, 'height': 15, 'material': 'ice'},
                {'x': 800, 'y': 340, 'width': 15, 'height': 15, 'material': 'ice'},
                
                # Reinforcements
                {'x': 650, 'y': 460, 'width': 60, 'height': 15, 'material': 'stone'},
                {'x': 890, 'y': 460, 'width': 60, 'height': 15, 'material': 'stone'},
                {'x': 700, 'y': 300, 'width': 60, 'height': 15, 'material': 'wood'},
                {'x': 840, 'y': 300, 'width': 60, 'height': 15, 'material': 'wood'}
            ]
        }
