#!/usr/bin/env python3
"""
Simple fix for maze switching issues.
This script creates mazes one at a time with proper cleanup.
"""

import sys
import os
import matplotlib.pyplot as plt

# Add the current directory to the Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.maze_manager import MazeManager
from src.maze import Maze

def create_and_show_maze(difficulty):
    """Create and show a single maze, then clean up"""
    print(f"\n{'='*60}")
    print(f"CREATING {difficulty.upper()} MAZE")
    print(f"{'='*60}")
    
    # Create manager and maze
    manager = MazeManager()
    
    if difficulty == "easy":
        maze = manager.add_maze(5, 5)
        solver = "DepthFirstBacktracker"
    elif difficulty == "medium":
        maze = manager.add_maze(15, 15)
        solver = "BreadthFirst"
    elif difficulty == "hard":
        maze = Maze(25, 25, algorithm="bin_tree")
        maze = manager.add_existing_maze(maze)
        solver = "BiDirectional"
    elif difficulty == "expert":
        maze = manager.add_maze(35, 35)
        solver = "DepthFirstBacktracker"
    elif difficulty == "master":
        maze = Maze(50, 50, algorithm="bin_tree")
        maze = manager.add_existing_maze(maze)
        solver = "BiDirectional"
    else:
        print("Invalid difficulty")
        return
    
    print(f"✓ {difficulty} maze created ({maze.num_rows}x{maze.num_cols})")
    
    # Solve maze
    print(f"Solving with {solver}...")
    manager.solve_maze(maze.id, solver)
    print("✓ Maze solved!")
    
    # Set filename
    manager.set_filename(f"fix_{difficulty}")
    
    # Show maze
    print("Showing maze...")
    manager.show_maze(maze.id)
    plt.show(block=True)
    plt.close('all')  # Close all matplotlib windows
    
    # Show solution
    print("Showing solution...")
    manager.show_solution(maze.id)
    plt.show(block=True)
    plt.close('all')  # Close all matplotlib windows
    
    print(f"✓ {difficulty} maze completed!")
    print(f"Images saved: fix_{difficulty}_generation.png and fix_{difficulty}_solution.png")

def main():
    print("=== Maze Switching Fix ===")
    print("This script fixes the issue with switching between difficulty levels.")
    print("Each maze is created, displayed, and then properly cleaned up.")
    
    while True:
        print("\nAvailable difficulties:")
        print("1. Easy (5x5)")
        print("2. Medium (15x15)")
        print("3. Hard (25x25)")
        print("4. Expert (35x35)")
        print("5. Master (50x50)")
        print("6. Exit")
        
        try:
            choice = input("\nSelect difficulty (1-6): ").strip()
            
            if choice == "6":
                print("Exiting...")
                break
            elif choice == "1":
                create_and_show_maze("easy")
            elif choice == "2":
                create_and_show_maze("medium")
            elif choice == "3":
                create_and_show_maze("hard")
            elif choice == "4":
                create_and_show_maze("expert")
            elif choice == "5":
                create_and_show_maze("master")
            else:
                print("Please enter 1-6")
                continue
            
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