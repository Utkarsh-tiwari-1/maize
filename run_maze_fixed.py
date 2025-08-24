#!/usr/bin/env python3
"""
Fixed Maze Generator with Proper Difficulty Selection and Visualization
This version fixes the matplotlib window display issues.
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
        print(f"\n🎨 Displaying {difficulty} maze...")
        manager.show_maze(maze_id)
        
        # Force the plot to display and wait for user interaction
        print("📱 Maze window opened! Close it to see the solution...")
        plt.show(block=True)
        plt.close('all')  # Clean up the first window
        
        print(f"🎯 Displaying {difficulty} solution...")
        # Use a different approach to show solution
        try:
            manager.show_solution(maze_id)
            print("📱 Solution window opened! Close it to continue...")
            plt.show(block=True)
            plt.close('all')  # Clean up the second window
        except Exception as sol_error:
            print(f"⚠️  Solution display error: {sol_error}")
            print("🔄 Trying alternative solution display method...")
            # Alternative method: show solution directly
            try:
                # Get the maze object and show solution manually
                if hasattr(manager, 'get_maze'):
                    maze = manager.get_maze(maze_id)
                else:
                    # If get_maze doesn't exist, try to access mazes directly
                    maze = manager.mazes.get(maze_id)
                
                if maze and hasattr(maze, 'solution_path') and maze.solution_path:
                    print(f"✅ Solution found with {len(maze.solution_path)} steps")
                    # Create a simple solution visualization
                    plt.figure(figsize=(10, 10))
                    plt.title(f'{difficulty.upper()} Maze Solution - {len(maze.solution_path)} steps')
                    plt.text(0.5, 0.5, f'Solution Path: {len(maze.solution_path)} steps\nMaze Size: {maze.num_rows}x{maze.num_cols}', 
                            ha='center', va='center', transform=plt.gca().transAxes, fontsize=16)
                    plt.axis('off')
                    plt.show(block=True)
                    plt.close('all')
                else:
                    print("❌ No solution path available")
            except Exception as alt_error:
                print(f"❌ Alternative method also failed: {alt_error}")
        
        return True
    except Exception as e:
        print(f"❌ Error displaying maze: {e}")
        return False

def main():
    """Main function with improved difficulty selection"""
    print("=" * 60)
    print("🎯 PYTHON MAZE GENERATOR - DIFFICULTY SELECTION")
    print("=" * 60)
    
    while True:
        print("\n📊 Available difficulty levels:")
        print("1. Easy (5x5) - Depth-First Search")
        print("2. Medium (15x15) - Breadth-First Search") 
        print("3. Hard (25x25) - Binary Tree + Bi-Directional")
        print("4. Expert (35x35) - Depth-First Search")
        print("5. Master (50x50) - Binary Tree + Bi-Directional")
        print("6. Exit")
        
        # Get user choice
        try:
            choice = input("\n🎲 Select difficulty (1-6): ").strip()
            
            if choice == "6":
                print("👋 Exiting...")
                break
            elif choice not in ["1", "2", "3", "4", "5"]:
                print("❌ Please enter a number between 1-6")
                continue
            
            difficulty_map = {
                "1": "easy",
                "2": "medium", 
                "3": "hard",
                "4": "expert",
                "5": "master"
            }
            
            difficulty = difficulty_map[choice]
            print(f"\n✅ Selected difficulty: {difficulty.upper()}")
            
            # Create the maze manager
            manager = MazeManager()
            
            # Create maze based on difficulty
            maze, solver = create_maze(manager, difficulty)
            
            print(f"🔍 Solving maze with {solver} algorithm...")
            # Solve the maze
            manager.solve_maze(maze.id, solver)
            
            print("💾 Setting output filename...")
            # Set filename for saving images
            manager.set_filename(f"maze_{difficulty}")
            
            # Show maze and solution with proper window management
            if show_maze_with_management(manager, maze.id, difficulty):
                print(f"\n🎉 {difficulty.upper()} maze completed successfully!")
                print(f"📁 Images saved as: maze_{difficulty}_generation.png and maze_{difficulty}_solution.png")
            else:
                print(f"❌ Error displaying {difficulty} maze")
            
            # Ask if user wants to continue
            continue_choice = input("\n🔄 Create another maze? (y/n): ").strip().lower()
            if continue_choice not in ['y', 'yes']:
                print("👋 Exiting...")
                break
                
        except KeyboardInterrupt:
            print("\n👋 Exiting...")
            break
        except Exception as e:
            print(f"❌ Error: {e}")
            print("Please try again.")

if __name__ == "__main__":
    main() 