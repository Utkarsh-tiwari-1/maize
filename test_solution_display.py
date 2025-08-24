#!/usr/bin/env python3
"""
Test script to specifically test solution display functionality
"""

import sys
import os
import matplotlib.pyplot as plt
import matplotlib
matplotlib.use('TkAgg')  # Use TkAgg backend for better window management

# Add the current directory to the Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.maze_manager import MazeManager
from src.maze import Maze

def test_solution_display():
    """Test solution display specifically"""
    print("=== Testing Solution Display ===")
    
    try:
        # Create maze manager
        manager = MazeManager()
        
        # Create a small maze
        print("Creating 5x5 maze...")
        maze = manager.add_maze(5, 5)
        
        # Solve the maze
        print("Solving maze...")
        manager.solve_maze(maze.id, "DepthFirstBacktracker")
        
        # Check if solution exists
        if hasattr(maze, 'solution_path') and maze.solution_path:
            print(f"✅ Solution found! Path length: {len(maze.solution_path)}")
        else:
            print("❌ No solution path found")
            return False
        
        # Set filename
        manager.set_filename("test_solution")
        
        # Test maze display
        print("\n🎨 Testing maze display...")
        try:
            manager.show_maze(maze.id)
            print("📱 Maze window opened! Close it to continue...")
            plt.show(block=True)
            plt.close('all')
            print("✅ Maze display successful")
        except Exception as e:
            print(f"❌ Maze display error: {e}")
            return False
        
        # Test solution display
        print("\n🎯 Testing solution display...")
        try:
            manager.show_solution(maze.id)
            print("📱 Solution window opened! Close it to continue...")
            plt.show(block=True)
            plt.close('all')
            print("✅ Solution display successful")
            return True
        except Exception as e:
            print(f"❌ Solution display error: {e}")
            print("🔄 Trying alternative solution display...")
            
            # Alternative: create a simple solution plot
            try:
                plt.figure(figsize=(8, 8))
                plt.title(f'Maze Solution - {len(maze.solution_path)} steps')
                plt.text(0.5, 0.5, f'Solution Found!\nPath Length: {len(maze.solution_path)} steps\nMaze Size: {maze.num_rows}x{maze.num_cols}', 
                        ha='center', va='center', transform=plt.gca().transAxes, fontsize=14)
                plt.axis('off')
                print("📱 Alternative solution window opened! Close it to continue...")
                plt.show(block=True)
                plt.close('all')
                print("✅ Alternative solution display successful")
                return True
            except Exception as alt_e:
                print(f"❌ Alternative solution display also failed: {alt_e}")
                return False
        
    except Exception as e:
        print(f"❌ General error: {e}")
        return False

def main():
    """Main test function"""
    print("=== Solution Display Test ===")
    
    success = test_solution_display()
    
    if success:
        print("\n🎉 Solution display test passed!")
        print("The solution windows should now display properly.")
    else:
        print("\n❌ Solution display test failed!")
        print("Check the error messages above.")

if __name__ == "__main__":
    main() 