#!/usr/bin/env python3
"""
Test script to verify all difficulty levels work correctly.
Run this from the project root directory.
"""

import sys
import os

# Add the current directory to the Python path so src imports work
current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, current_dir)

# Import the maze components
from src.maze_manager import MazeManager
from src.maze import Maze

def test_difficulty_level(name, size, algorithm, solver):
    """Test a specific difficulty level"""
    print(f"\n{'='*50}")
    print(f"Testing {name} Level ({size}x{size})")
    print(f"Algorithm: {algorithm}, Solver: {solver}")
    print(f"{'='*50}")
    
    try:
        # Create the maze manager
        manager = MazeManager()
        
        # Create maze with specified algorithm
        if algorithm == "bin_tree":
            maze = Maze(size, size, algorithm="bin_tree")
            maze = manager.add_existing_maze(maze)
        else:
            maze = manager.add_maze(size, size)
        
        print(f"✓ {name} maze created successfully")
        
        # Solve maze
        print(f"Solving {name} maze...")
        manager.solve_maze(maze.id, solver)
        print(f"✓ {name} maze solved successfully")
        
        # Set filename
        filename = f"test_{name.lower()}"
        manager.set_filename(filename)
        
        print(f"✓ {name} level test completed successfully!")
        return True
        
    except Exception as e:
        print(f"✗ Error with {name} level: {e}")
        return False

def main():
    print("=== Testing All Maze Difficulty Levels ===")
    
    # Define all difficulty levels to test
    test_levels = [
        ("Easy", 5, "dfs_backtrack", "DepthFirstBacktracker"),
        ("Medium", 15, "dfs_backtrack", "BreadthFirst"),
        ("Hard", 25, "bin_tree", "BiDirectional"),
        ("Expert", 35, "dfs_backtrack", "DepthFirstBacktracker"),
        ("Master", 50, "bin_tree", "BiDirectional")
    ]
    
    success_count = 0
    total_count = len(test_levels)
    
    for name, size, algorithm, solver in test_levels:
        if test_difficulty_level(name, size, algorithm, solver):
            success_count += 1
    
    print(f"\n{'='*50}")
    print(f"TEST RESULTS: {success_count}/{total_count} levels passed")
    print(f"{'='*50}")
    
    if success_count == total_count:
        print("🎉 All difficulty levels are working correctly!")
        print("Your enhanced maze program is ready to use!")
    else:
        print(f"⚠️  {total_count - success_count} level(s) had issues")
        print("Check the error messages above for details")

if __name__ == "__main__":
    main() 