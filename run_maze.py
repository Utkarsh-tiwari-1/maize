#!/usr/bin/env python3
"""
Enhanced maze runner script with multiple difficulty levels.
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

def create_maze(manager, difficulty):
    """Create a maze based on difficulty level"""
    if difficulty == "easy":
        size = 5
        algorithm = "dfs_backtrack"
        solver = "DepthFirstBacktracker"
        print(f"Creating EASY maze ({size}x{size}) with Depth-First Search...")
    elif difficulty == "medium":
        size = 15
        algorithm = "dfs_backtrack"
        solver = "BreadthFirst"
        print(f"Creating MEDIUM maze ({size}x{size}) with Breadth-First Search...")
    elif difficulty == "hard":
        size = 25
        algorithm = "bin_tree"
        solver = "BiDirectional"
        print(f"Creating HARD maze ({size}x{size}) with Binary Tree algorithm...")
    elif difficulty == "expert":
        size = 35
        algorithm = "dfs_backtrack"
        solver = "DepthFirstBacktracker"
        print(f"Creating EXPERT maze ({size}x{size}) with Depth-First Search...")
    elif difficulty == "master":
        size = 50
        algorithm = "bin_tree"
        solver = "BiDirectional"
        print(f"Creating MASTER maze ({size}x{size}) with Binary Tree algorithm...")
    else:
        print("Invalid difficulty level. Using easy.")
        size = 5
        algorithm = "dfs_backtrack"
        solver = "DepthFirstBacktracker"
    
    # Create maze with specified algorithm
    if algorithm == "bin_tree":
        maze = Maze(size, size, algorithm="bin_tree")
        maze = manager.add_existing_maze(maze)
    else:
        maze = manager.add_maze(size, size)
    
    return maze, solver

def main():
    print("=== Python Maze Generator and Solver - Enhanced Edition ===")
    print("\nAvailable difficulty levels:")
    print("1. Easy (5x5) - Depth-First Search")
    print("2. Medium (15x15) - Breadth-First Search") 
    print("3. Hard (25x25) - Binary Tree + Bi-Directional")
    print("4. Expert (35x35) - Depth-First Search")
    print("5. Master (50x50) - Binary Tree + Bi-Directional")
    
    # Get user choice
    while True:
        try:
            choice = input("\nSelect difficulty (1-5) or press Enter for Easy: ").strip()
            if choice == "":
                choice = "1"
            
            difficulty_map = {
                "1": "easy",
                "2": "medium", 
                "3": "hard",
                "4": "expert",
                "5": "master"
            }
            
            if choice in difficulty_map:
                difficulty = difficulty_map[choice]
                break
            else:
                print("Please enter a number between 1-5")
        except KeyboardInterrupt:
            print("\nExiting...")
            return
        except:
            print("Invalid input. Please try again.")
    
    print(f"\nSelected difficulty: {difficulty.upper()}")
    
    # Create the maze manager
    manager = MazeManager()
    
    # Create maze based on difficulty
    maze, solver = create_maze(manager, difficulty)
    
    print(f"Solving maze with {solver} algorithm...")
    # Solve the maze
    manager.solve_maze(maze.id, solver)
    
    print("Setting output filename...")
    # Set filename for saving images
    manager.set_filename(f"maze_{difficulty}")
    
    print("Displaying the maze...")
    # Show the unsolved maze
    manager.show_maze(maze.id)
    
    print("Displaying the solution...")
    # Show the maze with solution path
    manager.show_solution(maze.id)
    
    print(f"\n{difficulty.upper()} maze generation and solving completed successfully!")
    print(f"Check the generated images: maze_{difficulty}_generation.png and maze_{difficulty}_solution.png")
    
    # Ask if user wants to see generation animation
    try:
        show_animation = input("\nShow generation animation? (y/n): ").strip().lower()
        if show_animation in ['y', 'yes']:
            print("Showing generation animation...")
            manager.show_generation_animation(maze.id)
    except KeyboardInterrupt:
        pass

if __name__ == "__main__":
    main() 