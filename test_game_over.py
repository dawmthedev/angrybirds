#!/usr/bin/env python3
"""
Test script to verify game over condition works correctly
This script simulates running out of birds to test the fix
"""

import pygame
import sys
import time

# Add the current directory to the path so we can import our modules
sys.path.append('.')

from main import Game

def test_game_over_condition():
    """Test that game over triggers when birds are depleted"""
    print("🧪 Testing Game Over Condition...")
    
    # Initialize pygame
    pygame.init()
    
    # Create game instance
    game = Game()
    
    # Start level 1
    game.new_game(1)
    
    print(f"✅ Level {game.level_manager.current_level} started")
    print(f"📊 Initial state - Birds: {len(game.birds)}, Pigs: {len(game.pigs)}")
    
    # Simulate using all birds
    birds_used = 0
    while game.birds:
        birds_used += 1
        
        # Launch the current bird
        if game.active_bird and not game.bird_launched:
            # Simulate a weak launch that goes out of bounds
            game.active_bird.velocity = [-50, -100]  # Launch left and up
            game.active_bird.launched = True
            game.bird_launched = True
            print(f"🐦 Launching bird {birds_used}")
        
        # Update game physics for a few frames
        for _ in range(10):
            game.update(0.016)  # 60 FPS timestep
        
        # Check if bird is out of bounds or stopped
        if game.active_bird:
            if (game.active_bird.position[0] < -100 or 
                game.active_bird.position[1] < -100):
                print(f"🎯 Bird {birds_used} went out of bounds")
                # Remove bird manually to simulate game logic
                game.birds.remove(game.active_bird)
                game.active_bird = None
                game.bird_launched = False
                
                # Set next bird as active if available
                if game.birds:
                    game.active_bird = game.birds[0]
                    game.active_bird.position = [game.slingshot.x, game.slingshot.y]
        
        # Check win/lose conditions
        if game.game_state == "GAME_OVER":
            print(f"✅ Game Over detected after using {birds_used} birds")
            print(f"📊 Final state - Birds: {len(game.birds)}, Pigs: {len(game.pigs)}")
            return True
        elif game.game_state == "VICTORY":
            print(f"🎉 Victory detected (unexpected in this test)")
            return False
    
    # After using all birds, wait a bit then check
    print("⏳ Waiting for game over condition...")
    time.sleep(1.0)  # Wait 1 second to ensure time passes
    
    for i in range(10):  # Check multiple times
        game.update(0.016)
        time.sleep(0.01)  # Small delay
        
        # Debug info
        current_time = pygame.time.get_ticks() / 1000.0
        time_since_start = current_time - game.level_start_time
        
        print(f"🔍 Check {i+1}: State={game.game_state}, Birds={len(game.birds)}, Active={game.active_bird is not None}, Time={time_since_start:.2f}")
        
        if game.game_state == "GAME_OVER":
            print(f"✅ Game Over detected after all birds used")
            return True
        
    print(f"❌ Game Over NOT detected after 10 checks. State: {game.game_state}")
    print(f"📊 Final state - Birds: {len(game.birds)}, Active: {game.active_bird is not None}")
    return False

def main():
    """Run the test"""
    print("🎮 Angry Birds - Game Over Fix Test")
    print("=" * 50)
    
    try:
        result = test_game_over_condition()
        
        print("\n" + "=" * 50)
        if result:
            print("✅ TEST PASSED: Game Over condition works correctly!")
            print("🎯 The fix successfully detects when birds are depleted.")
        else:
            print("❌ TEST FAILED: Game Over condition not working!")
            print("🔧 The fix may need further adjustment.")
        
        print("=" * 50)
        
    except Exception as e:
        print(f"❌ TEST ERROR: {e}")
        print("🔧 There may be an issue with the test setup.")
    
    finally:
        pygame.quit()

if __name__ == "__main__":
    main()
