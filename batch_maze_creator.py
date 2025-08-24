#!/usr/bin/env python3
"""
Batch maze creator - creates multiple mazes without blocking windows.
Run this from the project root directory.
"""

import sys
import os
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend

# Add the current directory to the Python path so src imports work
current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, current_dir)

# Import the maze components
from src.maze_manager import MazeManager
from src.maze import Maze

def create_batch_mazes():
    """Create all difficulty levels in batch mode"""
    print("=== Batch Maze Creator - All Difficulty Levels ===")
    
    # Define all difficulty levels
    difficulties = [
        ("Easy", 5, "dfs_backtrack", "DepthFirstBacktracker"),
        ("Medium", 15, "dfs_backtrack", "BreadthFirst"),
        ("Hard", 25, "bin_tree", "BiDirectional"),
        ("Expert", 35, "dfs_backtrack", "DepthFirstBacktracker"),
        ("Master", 50, "bin_tree", "BiDirectional")
    ]
    
    # Create the maze manager
    manager = MazeManager()
    
    for name, size, algorithm, solver in difficulties:
        print(f"\n{'='*50}")
        print(f"Creating {name} maze ({size}x{size})...")
        print(f"Algorithm: {algorithm}, Solver: {solver}")
        print(f"{'='*50}")
        
        try:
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
            
            # Set filename and save images
            filename = f"batch_{name.lower()}"
            manager.set_filename(filename)
            
            # Show maze (this will save images without displaying windows)
            print(f"Displaying {name} maze...")
            manager.show_maze(maze.id)
            
            print(f"Displaying {name} solution...")
            manager.show_solution(maze.id)
            
            print(f"✓ {name} level completed - images saved!")
            
        except Exception as e:
            print(f"✗ Error with {name} maze: {e}")
            continue
    
    print(f"\n{'='*50}")
    print("BATCH CREATION COMPLETED!")
    print("All maze images have been saved to your project directory.")
    print(f"{'='*50}")
    
    # List all generated files
    print("\nGenerated files:")
    for name, _, _, _ in difficulties:
        filename = f"batch_{name.lower()}"
        print(f"  {filename}_generation.png - {name} maze")
        print(f"  {filename}_solution.png - {name} solution")

def create_single_batch_maze(difficulty_name):
    """Create a single maze in batch mode"""
    print(f"=== Batch Mode: {difficulty_name} Level ===")
    
    # Create the maze manager
    manager = MazeManager()
    
    # Map difficulty to parameters
    difficulty_map = {
        "easy": (5, "dfs_backtrack", "DepthFirstBacktracker"),
        "medium": (15, "dfs_backtrack", "BreadthFirst"),
        "hard": (25, "bin_tree", "BiDirectional"),
        "expert": (35, "dfs_backtrack", "DepthFirstBacktracker"),
        "master": (50, "bin_tree", "BiDirectional")
    }
    
    if difficulty_name.lower() not in difficulty_map:
        print(f"Unknown difficulty: {difficulty_name}")
        return
    
    size, algorithm, solver = difficulty_map[difficulty_name.lower()]
    
    print(f"Creating {difficulty_name} maze ({size}x{size})...")
    print(f"Algorithm: {algorithm}, Solver: {solver}")
    
    try:
        # Create maze
        if algorithm == "bin_tree":
            maze = Maze(size, size, algorithm="bin_tree")
            maze = manager.add_existing_maze(maze)
        else:
            maze = manager.add_maze(size, size)
        
        # Solve maze
        print(f"Solving {difficulty_name} maze...")
        manager.solve_maze(maze.id, solver)
        
        # Set filename
        filename = f"batch_{difficulty_name.lower()}"
        manager.set_filename(filename)
        
        # Show maze and solution (saves images)
        print(f"Displaying {difficulty_name} maze...")
        manager.show_maze(maze.id)
        
        print(f"Displaying {difficulty_name} solution...")
        manager.show_solution(maze.id)
        
        print(f"✓ {difficulty_name} maze completed - images saved!")
        print(f"Files: {filename}_generation.png and {filename}_solution.png")
        
    except Exception as e:
        print(f"Error: {e}")

def main():
    print("Choose batch mode:")
    print("1. Create all difficulty levels (no windows)")
    print("2. Create single difficulty level")
    print("3. Exit")
    
    while True:
        try:
            choice = input("\nSelect option (1-3): ").strip()
            
            if choice == "1":
                create_batch_mazes()
                break
            elif choice == "2":
                print("\nAvailable difficulties: easy, medium, hard, expert, master")
                difficulty = input("Enter difficulty level: ").strip().lower()
                if difficulty in ["easy", "medium", "hard", "expert", "master"]:
                    create_single_batch_maze(difficulty)
                else:
                    print("Invalid difficulty level")
                break
            elif choice == "3":
                print("Exiting...")
                break
            else:
                print("Please enter 1, 2, or 3")
        except KeyboardInterrupt:
            print("\nExiting...")
            break
        except Exception as e:
            print(f"Invalid input: {e}. Please try again.")

if __name__ == "__main__":
    main() 