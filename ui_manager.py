"""
UI Manager Module
Handles all user interface elements:
- Main menu
- Pause menu
- HUD (Heads-Up Display)
- Victory/Game Over screens
- Buttons and text rendering
"""

import pygame

class Button:
    """Simple button class for menu interactions"""
    
    def __init__(self, x, y, width, height, text, color, text_color):
        """Initialize button with position, size, and appearance"""
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.color = color
        self.text_color = text_color
        self.hover_color = tuple(min(255, c + 30) for c in color)
        self.is_hovered = False
        
    def draw(self, screen, font):
        """Draw button on screen"""
        color = self.hover_color if self.is_hovered else self.color
        pygame.draw.rect(screen, color, self.rect, border_radius=10)
        pygame.draw.rect(screen, (0, 0, 0), self.rect, 3, border_radius=10)
        
        text_surface = font.render(self.text, True, self.text_color)
        text_rect = text_surface.get_rect(center=self.rect.center)
        screen.blit(text_surface, text_rect)
        
    def check_hover(self, mouse_pos):
        """Check if mouse is hovering over button"""
        self.is_hovered = self.rect.collidepoint(mouse_pos)
        return self.is_hovered
        
    def is_clicked(self, mouse_pos):
        """Check if button was clicked"""
        return self.rect.collidepoint(mouse_pos)


class UIManager:
    """
    Manages all UI elements and screens
    Handles rendering of menus, HUD, and game screens
    """
    
    def __init__(self, screen_width, screen_height):
        """Initialize UI manager with screen dimensions"""
        self.screen_width = screen_width
        self.screen_height = screen_height
        
        # Fonts
        self.title_font = pygame.font.Font(None, 80)
        self.large_font = pygame.font.Font(None, 60)
        self.medium_font = pygame.font.Font(None, 40)
        self.small_font = pygame.font.Font(None, 30)
        
        # Colors
        self.button_color = (100, 200, 100)
        self.button_text_color = (255, 255, 255)
        self.overlay_color = (0, 0, 0, 180)
        
        # Create buttons
        self.create_buttons()
        
    def create_buttons(self):
        """Create all menu buttons"""
        center_x = self.screen_width // 2
        
        # Main menu buttons
        self.menu_start_button = Button(
            center_x - 100, 300, 200, 60,
            "START", self.button_color, self.button_text_color
        )
        self.menu_quit_button = Button(
            center_x - 100, 500, 200, 60,
            "QUIT", (200, 100, 100), self.button_text_color
        )
        
        # Level selection buttons for main menu
        self.level_buttons = []
        level_start_y = 350
        for i in range(10):
            row = i // 5
            col = i % 5
            x = center_x - 250 + col * 100
            y = level_start_y + row * 70
            self.level_buttons.append(
                Button(x, y, 80, 50, f"Level {i+1}", 
                      (100, 150, 200), self.button_text_color)
            )
        
        # Pause menu buttons
        self.pause_resume_button = Button(
            center_x - 100, 250, 200, 60,
            "RESUME", self.button_color, self.button_text_color
        )
        self.pause_restart_button = Button(
            center_x - 100, 330, 200, 60,
            "RESTART", (200, 150, 100), self.button_text_color
        )
        self.pause_menu_button = Button(
            center_x - 100, 410, 200, 60,
            "MAIN MENU", (150, 150, 200), self.button_text_color
        )
        
        # Victory screen buttons
        self.victory_next_button = Button(
            center_x - 100, 350, 200, 60,
            "NEXT LEVEL", self.button_color, self.button_text_color
        )
        self.victory_menu_button = Button(
            center_x - 100, 430, 200, 60,
            "MAIN MENU", (150, 150, 200), self.button_text_color
        )
        
        # Game over buttons
        self.gameover_restart_button = Button(
            center_x - 100, 350, 200, 60,
            "RETRY", (200, 150, 100), self.button_text_color
        )
        self.gameover_menu_button = Button(
            center_x - 100, 430, 200, 60,
            "MAIN MENU", (150, 150, 200), self.button_text_color
        )
        
    def draw_menu(self, screen):
        """Draw main menu screen"""
        # Background gradient effect
        for i in range(self.screen_height):
            color_value = 135 + int((i / self.screen_height) * 50)
            pygame.draw.line(screen, (color_value, 206, 235), 
                           (0, i), (self.screen_width, i))
        
        # Title
        title_text = self.title_font.render("ANGRY BIRDS", True, (255, 50, 50))
        title_rect = title_text.get_rect(center=(self.screen_width // 2, 150))
        
        # Title shadow
        shadow_text = self.title_font.render("ANGRY BIRDS", True, (100, 0, 0))
        shadow_rect = shadow_text.get_rect(center=(self.screen_width // 2 + 3, 153))
        screen.blit(shadow_text, shadow_rect)
        screen.blit(title_text, title_rect)
        
        # Subtitle
        subtitle_text = self.medium_font.render("Pygame Remake", True, (50, 50, 50))
        subtitle_rect = subtitle_text.get_rect(center=(self.screen_width // 2, 220))
        screen.blit(subtitle_text, subtitle_rect)
        
        # Instructions
        instructions = [
            "Click and drag to aim",
            "Release to launch bird",
            "Destroy all pigs to win!",
            "Press ESC to pause"
        ]
        
        y_offset = 500
        for instruction in instructions:
            inst_text = self.small_font.render(instruction, True, (50, 50, 50))
            inst_rect = inst_text.get_rect(center=(self.screen_width // 2, y_offset))
            screen.blit(inst_text, inst_rect)
            y_offset += 35
        
        # Draw buttons
        mouse_pos = pygame.mouse.get_pos()
        self.menu_start_button.check_hover(mouse_pos)
        self.menu_quit_button.check_hover(mouse_pos)
        
        # Draw level selection buttons
        level_select_text = self.medium_font.render("Select Level:", True, (50, 50, 50))
        level_select_rect = level_select_text.get_rect(center=(self.screen_width // 2, 320))
        screen.blit(level_select_text, level_select_rect)
        
        for button in self.level_buttons:
            button.check_hover(mouse_pos)
            button.draw(screen, self.small_font)
        
        self.menu_start_button.draw(screen, self.medium_font)
        self.menu_quit_button.draw(screen, self.medium_font)
        
    def draw_pause_menu(self, screen):
        """Draw pause menu overlay"""
        # Semi-transparent overlay
        overlay = pygame.Surface((self.screen_width, self.screen_height))
        overlay.set_alpha(180)
        overlay.fill((0, 0, 0))
        screen.blit(overlay, (0, 0))
        
        # Pause title
        pause_text = self.large_font.render("PAUSED", True, (255, 255, 255))
        pause_rect = pause_text.get_rect(center=(self.screen_width // 2, 150))
        screen.blit(pause_text, pause_rect)
        
        # Draw buttons
        mouse_pos = pygame.mouse.get_pos()
        self.pause_resume_button.check_hover(mouse_pos)
        self.pause_restart_button.check_hover(mouse_pos)
        self.pause_menu_button.check_hover(mouse_pos)
        
        self.pause_resume_button.draw(screen, self.medium_font)
        self.pause_restart_button.draw(screen, self.medium_font)
        self.pause_menu_button.draw(screen, self.medium_font)
        
    def draw_hud(self, screen, birds_remaining, pigs_remaining, current_level):
        """
        Draw heads-up display during gameplay
        
        Args:
            screen: Pygame screen surface
            birds_remaining: Number of birds left
            pigs_remaining: Number of pigs left
            current_level: Current level number
        """
        # Background panel
        panel_rect = pygame.Rect(10, 10, 300, 80)
        pygame.draw.rect(screen, (50, 50, 50, 200), panel_rect, border_radius=10)
        pygame.draw.rect(screen, (255, 255, 255), panel_rect, 2, border_radius=10)
        
        # Level number
        level_text = self.medium_font.render(f"Level {current_level}", True, (255, 255, 255))
        screen.blit(level_text, (20, 20))
        
        # Birds remaining
        birds_text = self.small_font.render(f"Birds: {birds_remaining}", True, (255, 200, 200))
        screen.blit(birds_text, (20, 55))
        
        # Pigs remaining
        pigs_text = self.small_font.render(f"Pigs: {pigs_remaining}", True, (200, 255, 200))
        screen.blit(pigs_text, (150, 55))
        
        # Controls hint
        hint_text = self.small_font.render("ESC: Pause | R: Restart", True, (200, 200, 200))
        hint_rect = hint_text.get_rect(topright=(self.screen_width - 20, 20))
        screen.blit(hint_text, hint_rect)
        
    def draw_victory_screen(self, screen, level_completed):
        """Draw victory screen"""
        # Semi-transparent overlay
        overlay = pygame.Surface((self.screen_width, self.screen_height))
        overlay.set_alpha(200)
        overlay.fill((0, 50, 0))
        screen.blit(overlay, (0, 0))
        
        # Victory title
        victory_text = self.large_font.render("LEVEL COMPLETE!", True, (255, 255, 100))
        victory_rect = victory_text.get_rect(center=(self.screen_width // 2, 150))
        screen.blit(victory_text, victory_rect)
        
        # Stars (simple representation)
        star_y = 250
        for i in range(3):
            star_x = self.screen_width // 2 - 100 + i * 100
            pygame.draw.polygon(screen, (255, 215, 0), [
                (star_x, star_y),
                (star_x + 15, star_y + 40),
                (star_x + 50, star_y + 40),
                (star_x + 25, star_y + 60),
                (star_x + 35, star_y + 95),
                (star_x, star_y + 75),
                (star_x - 35, star_y + 95),
                (star_x - 25, star_y + 60),
                (star_x - 50, star_y + 40),
                (star_x - 15, star_y + 40)
            ])
        
        # Draw buttons
        mouse_pos = pygame.mouse.get_pos()
        self.victory_next_button.check_hover(mouse_pos)
        self.victory_menu_button.check_hover(mouse_pos)
        
        self.victory_next_button.draw(screen, self.medium_font)
        self.victory_menu_button.draw(screen, self.medium_font)
        
    def draw_game_over_screen(self, screen):
        """Draw game over screen"""
        # Semi-transparent overlay
        overlay = pygame.Surface((self.screen_width, self.screen_height))
        overlay.set_alpha(200)
        overlay.fill((50, 0, 0))
        screen.blit(overlay, (0, 0))
        
        # Game over title
        gameover_text = self.large_font.render("LEVEL FAILED", True, (255, 100, 100))
        gameover_rect = gameover_text.get_rect(center=(self.screen_width // 2, 150))
        screen.blit(gameover_text, gameover_rect)
        
        # Message
        message_text = self.medium_font.render("Out of birds!", True, (255, 200, 200))
        message_rect = message_text.get_rect(center=(self.screen_width // 2, 250))
        screen.blit(message_text, message_rect)
        
        # Draw buttons
        mouse_pos = pygame.mouse.get_pos()
        self.gameover_restart_button.check_hover(mouse_pos)
        self.gameover_menu_button.check_hover(mouse_pos)
        
        self.gameover_restart_button.draw(screen, self.medium_font)
        self.gameover_menu_button.draw(screen, self.medium_font)
        
    def handle_click(self, mouse_pos, game_state, paused):
        """
        Handle button clicks and return action
        
        Args:
            mouse_pos: Mouse position tuple (x, y)
            game_state: Current game state
            paused: Whether game is paused
            
        Returns:
            str: Action to perform or None
        """
        if game_state == "MENU":
            if self.menu_start_button.is_clicked(mouse_pos):
                return "START"
            elif self.menu_quit_button.is_clicked(mouse_pos):
                return "QUIT"
            else:
                # Check level button clicks
                for i, button in enumerate(self.level_buttons):
                    if button.is_clicked(mouse_pos):
                        return f"LEVEL_{i+1}"
                
        elif game_state == "PLAYING" and paused:
            if self.pause_resume_button.is_clicked(mouse_pos):
                return "RESUME"
            elif self.pause_restart_button.is_clicked(mouse_pos):
                return "RESTART"
            elif self.pause_menu_button.is_clicked(mouse_pos):
                return "MENU"
                
        elif game_state == "VICTORY":
            if self.victory_next_button.is_clicked(mouse_pos):
                return "NEXT_LEVEL"
            elif self.victory_menu_button.is_clicked(mouse_pos):
                return "MENU"
                
        elif game_state == "GAME_OVER":
            if self.gameover_restart_button.is_clicked(mouse_pos):
                return "RESTART"
            elif self.gameover_menu_button.is_clicked(mouse_pos):
                return "MENU"
                
        return None
