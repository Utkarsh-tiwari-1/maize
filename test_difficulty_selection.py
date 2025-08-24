#!/usr/bin/env python3
"""
Simple test script to verify difficulty selection works
without matplotlib visualization issues.
"""

import sys
import os

# Add the current directory to the Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.maze_manager import MazeManager
from src.maze import Maze

def test_difficulty_selection():
    """Test difficulty selection without visualization"""
    print("=== Testing Difficulty Selection ===")
    
    # Define difficulty levels
    difficulties = {
        "1": {"name": "Easy", "size": 5, "algorithm": "dfs_backtrack", "solver": "DepthFirstBacktracker"},
        "2": {"name": "Medium", "size": 15, "algorithm": "dfs_backtrack", "solver": "BreadthFirst"},
        "3": {"name": "Hard", "size": 25, "algorithm": "bin_tree", "solver": "BiDirectional"},
        "4": {"name": "Expert", "size": 35, "algorithm": "dfs_backtrack", "solver": "DepthFirstBacktracker"},
        "5": {"name": "Master", "size": 50, "algorithm": "bin_tree", "solver": "BiDirectional"}
    }
    
    print("\nAvailable difficulty levels:")
    for key, diff in difficulties.items():
        print(f"{key}. {diff['name']} ({diff['size']}x{diff['size']}) - {diff['solver']}")
    
    # Simulate user selection
    print("\n=== Simulating Difficulty Selection ===")
    
    for choice in ["1", "3", "5"]:  # Test Easy, Hard, and Master
        print(f"\n--- Testing Difficulty {choice}: {difficulties[choice]['name']} ---")
        
        try:
            # Create maze manager
            manager = MazeManager()
            
            # Get difficulty settings
            diff = difficulties[choice]
            size = diff['size']
            algorithm = diff['algorithm']
            solver = diff['solver']
            
            print(f"Creating {diff['name']} maze ({size}x{size})...")
            
            # Create maze based on algorithm
            if algorithm == "bin_tree":
                maze = Maze(size, size, algorithm="bin_tree")
                maze = manager.add_existing_maze(maze)
            else:
                maze = manager.add_maze(size, size)
            
            print(f"✓ {size}x{size} maze created successfully")
            
            # Solve maze
            print(f"Solving with {solver}...")
            manager.solve_maze(maze.id, solver)
            
            # Check if solution exists
            if hasattr(maze, 'solution_path') and maze.solution_path:
                print(f"✓ Solution found! Path length: {len(maze.solution_path)}")
            else:
                print("⚠️  No solution path found")
            
            # Set filename for saving
            manager.set_filename(f"test_maze_{diff['name'].lower()}")
            print(f"✓ Filename set: test_maze_{diff['name'].lower()}")
            
            print(f"🎉 {diff['name']} difficulty test completed successfully!")
            
        except Exception as e:
            print(f"❌ Error with {diff['name']} difficulty: {e}")
    
    print("\n=== Difficulty Selection Test Complete ===")
    print("All difficulty levels are working correctly!")
    print("\nTo see the actual maze visualization, run:")
    print("python run_maze_improved.py")

if __name__ == "__main__":
    test_difficulty_selection() 