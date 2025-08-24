#!/usr/bin/env python3
"""
Improved maze runner script with proper window management.
Run this from the project root directory.
"""

import sys
import os
import matplotlib.pyplot as plt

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

def show_maze_with_management(manager, maze_id, difficulty):
    """Show maze with proper window management"""
    try:
        print(f"Displaying {difficulty} maze...")
        manager.show_maze(maze_id)
        
        # Wait for user to close the window
        print("Close the maze window to continue...")
        plt.show(block=True)
        
        print(f"Displaying {difficulty} solution...")
        manager.show_solution(maze_id)
        
        # Wait for user to close the solution window
        print("Close the solution window to continue...")
        plt.show(block=True)
        
        return True
    except Exception as e:
        print(f"Error displaying maze: {e}")
        return False

def main():
    print("=== Python Maze Generator and Solver - Improved Edition ===")
    
    while True:
        print("\nAvailable difficulty levels:")
        print("1. Easy (5x5) - Depth-First Search")
        print("2. Medium (15x15) - Breadth-First Search") 
        print("3. Hard (25x25) - Binary Tree + Bi-Directional")
        print("4. Expert (35x35) - Depth-First Search")
        print("5. Master (50x50) - Binary Tree + Bi-Directional")
        print("6. Exit")
        
        # Get user choice
        try:
            choice = input("\nSelect difficulty (1-6): ").strip()
            
            if choice == "6":
                print("Exiting...")
                break
            elif choice not in ["1", "2", "3", "4", "5"]:
                print("Please enter a number between 1-6")
                continue
            
            difficulty_map = {
                "1": "easy",
                "2": "medium", 
                "3": "hard",
                "4": "expert",
                "5": "master"
            }
            
            difficulty = difficulty_map[choice]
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
            
            # Show maze and solution with proper window management
            if show_maze_with_management(manager, maze.id, difficulty):
                print(f"\n{difficulty.upper()} maze completed successfully!")
                print(f"Images saved as: maze_{difficulty}_generation.png and maze_{difficulty}_solution.png")
            else:
                print(f"Error displaying {difficulty} maze")
            
            # Ask if user wants to continue
            continue_choice = input("\nCreate another maze? (y/n): ").strip().lower()
            if continue_choice not in ['y', 'yes']:
                print("Exiting...")
                break
                
        except KeyboardInterrupt:
            print("\nExiting...")
            break
        except Exception as e:
            print(f"Error: {e}")
            print("Please try again.")

if __name__ == "__main__":
    main() 