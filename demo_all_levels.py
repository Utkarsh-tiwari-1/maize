#!/usr/bin/env python3
"""
Demo script that shows all maze difficulty levels automatically.
Run this from the project root directory.
"""

import sys
import os
import time

# Add the current directory to the Python path so src imports work
current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, current_dir)

# Import the maze components
from src.maze_manager import MazeManager
from src.maze import Maze

def demo_all_levels():
    """Demonstrate all difficulty levels"""
    print("=== Python Maze Generator - All Difficulty Levels Demo ===")
    
    # Create the maze manager
    manager = MazeManager()
    
    # Define all difficulty levels
    difficulties = [
        ("Easy", 5, "dfs_backtrack", "DepthFirstBacktracker"),
        ("Medium", 15, "dfs_backtrack", "BreadthFirst"),
        ("Hard", 25, "bin_tree", "BiDirectional"),
        ("Expert", 35, "dfs_backtrack", "DepthFirstBacktracker"),
        ("Master", 50, "bin_tree", "BiDirectional")
    ]
    
    for name, size, algorithm, solver in difficulties:
        print(f"\n{'='*50}")
        print(f"Generating {name} maze ({size}x{size})...")
        print(f"Algorithm: {algorithm}, Solver: {solver}")
        print(f"{'='*50}")
        
        try:
            # Create maze
            if algorithm == "bin_tree":
                maze = Maze(size, size, algorithm="bin_tree")
                maze = manager.add_existing_maze(maze)
            else:
                maze = manager.add_maze(size, size)
            
            # Solve maze
            print(f"Solving {name} maze...")
            manager.solve_maze(maze.id, solver)
            
            # Set filename
            filename = f"demo_{name.lower()}"
            manager.set_filename(filename)
            
            # Show maze (briefly)
            print(f"Displaying {name} maze...")
            manager.show_maze(maze.id)
            
            # Wait a bit before next maze
            time.sleep(2)
            
        except Exception as e:
            print(f"Error with {name} maze: {e}")
            continue
    
    print(f"\n{'='*50}")
    print("All difficulty levels demo completed!")
    print("Check the generated images in your project directory.")
    print(f"{'='*50}")

def demo_single_level(difficulty_name):
    """Demo a single difficulty level"""
    print(f"=== Demo: {difficulty_name} Level ===")
    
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
        filename = f"demo_{difficulty_name.lower()}"
        manager.set_filename(filename)
        
        # Show maze and solution
        print(f"Displaying {difficulty_name} maze...")
        manager.show_maze(maze.id)
        
        print(f"Displaying {difficulty_name} solution...")
        manager.show_solution(maze.id)
        
        print(f"{difficulty_name} maze demo completed!")
        
    except Exception as e:
        print(f"Error: {e}")

def main():
    print("Choose demo mode:")
    print("1. All difficulty levels (quick demo)")
    print("2. Single difficulty level")
    print("3. Exit")
    
    while True:
        try:
            choice = input("\nSelect option (1-3): ").strip()
            
            if choice == "1":
                demo_all_levels()
                break
            elif choice == "2":
                print("\nAvailable difficulties: easy, medium, hard, expert, master")
                difficulty = input("Enter difficulty level: ").strip().lower()
                if difficulty in ["easy", "medium", "hard", "expert", "master"]:
                    demo_single_level(difficulty)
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