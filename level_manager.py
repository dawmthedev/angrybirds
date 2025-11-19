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
        """Initialize level manager with level definitions"""
        self.current_level = 1
        self.max_level = 5
        
        # Define all levels
        self.levels = {
            1: self.create_level_1(),
            2: self.create_level_2(),
            3: self.create_level_3(),
            4: self.create_level_4(),
            5: self.create_level_5()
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
