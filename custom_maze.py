#!/usr/bin/env python3
"""
Custom maze creator script with full control over parameters.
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

def get_user_input():
    """Get maze parameters from user"""
    print("=== Custom Maze Creator ===")
    print("\nAvailable algorithms:")
    print("1. Depth-First Search (dfs_backtrack) - Creates complex, winding paths")
    print("2. Binary Tree (bin_tree) - Creates simpler, more structured paths")
    
    print("\nAvailable solvers:")
    print("1. DepthFirstBacktracker - Recursive depth-first search")
    print("2. BreadthFirst - Level-by-level search")
    print("3. BiDirectional - Search from both ends")
    
    # Get maze dimensions
    while True:
        try:
            rows = int(input("\nEnter number of rows (5-100): "))
            if 5 <= rows <= 100:
                break
            else:
                print("Please enter a number between 5 and 100")
        except ValueError:
            print("Please enter a valid number")
    
    while True:
        try:
            cols = int(input("Enter number of columns (5-100): "))
            if 5 <= cols <= 100:
                break
            else:
                print("Please enter a number between 5 and 100")
        except ValueError:
            print("Please enter a valid number")
    
    # Get algorithm choice
    while True:
        try:
            algo_choice = input("\nSelect algorithm (1-2) or press Enter for Depth-First: ").strip()
            if algo_choice == "":
                algo_choice = "1"
            
            if algo_choice == "1":
                algorithm = "dfs_backtrack"
                break
            elif algo_choice == "2":
                algorithm = "bin_tree"
                break
            else:
                print("Please enter 1 or 2")
        except:
            print("Invalid input. Please try again.")
    
    # Get solver choice
    while True:
        try:
            solver_choice = input("Select solver (1-3) or press Enter for DepthFirstBacktracker: ").strip()
            if solver_choice == "":
                solver_choice = "1"
            
            solver_map = {
                "1": "DepthFirstBacktracker",
                "2": "BreadthFirst",
                "3": "BiDirectional"
            }
            
            if solver_choice in solver_map:
                solver = solver_map[solver_choice]
                break
            else:
                print("Please enter 1, 2, or 3")
        except:
            print("Invalid input. Please try again.")
    
    return rows, cols, algorithm, solver

def create_custom_maze(rows, cols, algorithm, solver):
    """Create a custom maze with specified parameters"""
    print(f"\nCreating custom maze ({rows}x{cols})...")
    print(f"Algorithm: {algorithm}")
    print(f"Solver: {solver}")
    
    # Create the maze manager
    manager = MazeManager()
    
    try:
        # Create maze with specified algorithm
        if algorithm == "bin_tree":
            maze = Maze(rows, cols, algorithm="bin_tree")
            maze = manager.add_existing_maze(maze)
        else:
            maze = manager.add_maze(rows, cols)
        
        # Solve maze
        print(f"Solving maze with {solver}...")
        manager.solve_maze(maze.id, solver)
        
        # Set filename
        filename = f"custom_{rows}x{cols}_{algorithm}_{solver.lower()}"
        manager.set_filename(filename)
        
        # Show maze and solution
        print("Displaying maze...")
        manager.show_maze(maze.id)
        
        print("Displaying solution...")
        manager.show_solution(maze.id)
        
        # Ask about animations
        try:
            show_gen = input("\nShow generation animation? (y/n): ").strip().lower()
            if show_gen in ['y', 'yes']:
                print("Showing generation animation...")
                manager.show_generation_animation(maze.id)
            
            show_sol = input("Show solution animation? (y/n): ").strip().lower()
            if show_sol in ['y', 'yes']:
                print("Showing solution animation...")
                manager.show_solution_animation(maze.id)
        except KeyboardInterrupt:
            pass
        
        print(f"\nCustom maze completed successfully!")
        print(f"Images saved as: {filename}_generation.png and {filename}_solution.png")
        
    except Exception as e:
        print(f"Error creating maze: {e}")

def main():
    try:
        rows, cols, algorithm, solver = get_user_input()
        create_custom_maze(rows, cols, algorithm, solver)
    except KeyboardInterrupt:
        print("\nExiting...")
    except Exception as e:
        print(f"Unexpected error: {e}")

if __name__ == "__main__":
    main() 