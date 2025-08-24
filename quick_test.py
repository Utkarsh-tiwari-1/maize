#!/usr/bin/env python3
"""
Quick test script to verify enhanced maze functionality.
Run this from the project root directory.
"""

import sys
import os

# Add the current directory to the Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def test_basic_functionality():
    """Test basic maze creation and solving"""
    print("=== Testing Basic Maze Functionality ===")
    
    try:
        from src.maze_manager import MazeManager
        from src.maze import Maze
        
        # Test 1: Basic maze creation
        print("1. Testing basic maze creation...")
        manager = MazeManager()
        maze = manager.add_maze(5, 5)
        print(f"   ✓ 5x5 maze created successfully")
        
        # Test 2: Binary tree algorithm
        print("2. Testing binary tree algorithm...")
        maze2 = Maze(8, 8, algorithm="bin_tree")
        maze2 = manager.add_existing_maze(maze2)
        print(f"   ✓ 8x8 binary tree maze created successfully")
        
        # Test 3: Maze solving
        print("3. Testing maze solving...")
        manager.solve_maze(maze.id, "DepthFirstBacktracker")
        print(f"   ✓ Maze solved successfully")
        
        print("\n🎉 Basic functionality test passed!")
        return True
        
    except Exception as e:
        print(f"   ✗ Error: {e}")
        return False

def test_difficulty_levels():
    """Test different difficulty level configurations"""
    print("\n=== Testing Difficulty Level Configurations ===")
    
    try:
        from src.maze_manager import MazeManager
        from src.maze import Maze
        
        # Test different configurations
        test_configs = [
            ("Easy", 5, "dfs_backtrack", "DepthFirstBacktracker"),
            ("Medium", 15, "dfs_backtrack", "BreadthFirst"),
            ("Hard", 25, "bin_tree", "BiDirectional")
        ]
        
        manager = MazeManager()
        
        for name, size, algorithm, solver in test_configs:
            print(f"Testing {name} level ({size}x{size})...")
            
            if algorithm == "bin_tree":
                maze = Maze(size, size, algorithm="bin_tree")
                maze = manager.add_existing_maze(maze)
            else:
                maze = manager.add_maze(size, size)
            
            print(f"   ✓ {name} maze created")
            
            # Solve maze
            manager.solve_maze(maze.id, solver)
            print(f"   ✓ {name} maze solved with {solver}")
        
        print("\n🎉 Difficulty level configurations test passed!")
        return True
        
    except Exception as e:
        print(f"   ✗ Error: {e}")
        return False

def main():
    print("=== Enhanced Maze Program - Quick Test ===")
    
    # Test basic functionality
    basic_ok = test_basic_functionality()
    
    # Test difficulty levels
    levels_ok = test_difficulty_levels()
    
    print(f"\n{'='*50}")
    print("QUICK TEST RESULTS:")
    print(f"Basic functionality: {'✓ PASS' if basic_ok else '✗ FAIL'}")
    print(f"Difficulty levels: {'✓ PASS' if levels_ok else '✗ FAIL'}")
    print(f"{'='*50}")
    
    if basic_ok and levels_ok:
        print("\n🎉 All tests passed! Your enhanced maze program is working correctly!")
        print("\nYou can now use:")
        print("  python run_maze.py          - Interactive difficulty selection")
        print("  python demo_all_levels.py  - Demo all levels")
        print("  python custom_maze.py      - Create custom mazes")
    else:
        print("\n⚠️  Some tests failed. Check the error messages above.")

if __name__ == "__main__":
    main() 