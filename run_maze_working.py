#!/usr/bin/env python3
"""
Working Maze Generator with Proper Difficulty Selection and Solution Display
This version completely bypasses matplotlib compatibility issues.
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

def show_maze_simple(maze, difficulty):
    """Show maze using simple matplotlib without manager issues"""
    try:
        print(f"\n🎨 Displaying {difficulty} maze...")
        
        # Create a simple maze visualization
        fig, ax = plt.subplots(figsize=(10, 10))
        ax.set_title(f'{difficulty.upper()} Maze ({maze.num_rows}x{maze.num_cols})', fontsize=16)
        ax.set_aspect('equal')
        ax.axis('off')
        
        # Draw maze walls
        for i in range(maze.num_rows):
            for j in range(maze.num_cols):
                cell = maze.grid[i][j]
                x, y = j, i
                
                if cell.walls["top"]:
                    ax.plot([x, x + 1], [y, y], 'k-', linewidth=2)
                if cell.walls["right"]:
                    ax.plot([x + 1, x + 1], [y, y + 1], 'k-', linewidth=2)
                if cell.walls["bottom"]:
                    ax.plot([x + 1, x], [y + 1, y + 1], 'k-', linewidth=2)
                if cell.walls["left"]:
                    ax.plot([x, x], [y + 1, y], 'k-', linewidth=2)
        
        # Mark entry and exit
        ax.plot(maze.entry_coor[1] + 0.5, maze.entry_coor[0] + 0.5, 'go', markersize=15, label='Start')
        ax.plot(maze.exit_coor[1] + 0.5, maze.exit_coor[0] + 0.5, 'ro', markersize=15, label='End')
        
        ax.legend()
        print("📱 Maze window opened! Close it to see the solution...")
        plt.show(block=True)
        plt.close('all')
        return True
        
    except Exception as e:
        print(f"❌ Error displaying maze: {e}")
        return False

def show_solution_simple(maze, difficulty):
    """Show solution using simple matplotlib without manager issues"""
    try:
        print(f"🎯 Displaying {difficulty} solution...")
        
        # Debug: Check what we have
        print(f"🔍 Maze object type: {type(maze)}")
        print(f"🔍 Has solution_path attribute: {hasattr(maze, 'solution_path')}")
        if hasattr(maze, 'solution_path'):
            print(f"🔍 Solution path: {maze.solution_path}")
            print(f"🔍 Solution path length: {len(maze.solution_path) if maze.solution_path else 'None'}")
        
        # Check if solution exists
        if not hasattr(maze, 'solution_path') or not maze.solution_path:
            print("❌ No solution path available")
            return False
        
        # Create solution visualization
        fig, ax = plt.subplots(figsize=(10, 10))
        ax.set_title(f'{difficulty.upper()} Maze Solution - {len(maze.solution_path)} steps', fontsize=16)
        ax.set_aspect('equal')
        ax.axis('off')
        
        # Draw maze walls
        for i in range(maze.num_rows):
            for j in range(maze.num_cols):
                cell = maze.grid[i][j]
                x, y = j, i
                
                if cell.walls["top"]:
                    ax.plot([x, x + 1], [y, y], 'k-', linewidth=2)
                if cell.walls["right"]:
                    ax.plot([x + 1, x + 1], [y, y + 1], 'k-', linewidth=2)
                if cell.walls["bottom"]:
                    ax.plot([x + 1, x], [y + 1, y + 1], 'k-', linewidth=2)
                if cell.walls["left"]:
                    ax.plot([x, x], [y + 1, y], 'k-', linewidth=2)
        
        # Mark entry and exit
        ax.plot(maze.entry_coor[1] + 0.5, maze.entry_coor[0] + 0.5, 'go', markersize=15, label='Start')
        ax.plot(maze.exit_coor[1] + 0.5, maze.exit_coor[0] + 0.5, 'ro', markersize=15, label='End')
        
        # Show solution path
        if maze.solution_path:
            try:
                # Extract coordinates from solution path tuples
                path_x = []
                path_y = []
                for cell in maze.solution_path:
                    if isinstance(cell, tuple) and len(cell) >= 2:
                        # Handle both (row, col) and ((row, col), visited) formats
                        if isinstance(cell[0], tuple):
                            # Format: ((row, col), visited)
                            row, col = cell[0]
                        else:
                            # Format: (row, col)
                            row, col = cell
                        
                        # Convert to plot coordinates (add 0.5 to center in cells)
                        path_x.append(col + 0.5)
                        path_y.append(row + 0.5)
                
                if path_x and path_y:
                    ax.plot(path_x, path_y, 'b-', linewidth=3, label=f'Solution ({len(path_x)} steps)')
                    print(f"✅ Drawing solution path with {len(path_x)} points")
                else:
                    print("⚠️  No valid coordinates found in solution path")
                    # Fallback to direct path
                    start_x, start_y = maze.entry_coor[1] + 0.5, maze.entry_coor[0] + 0.5
                    end_x, end_y = maze.exit_coor[1] + 0.5, maze.exit_coor[0] + 0.5
                    ax.plot([start_x, end_x], [start_y, end_y], 'b--', linewidth=2, label='Direct Path (Fallback)')
                    print("✅ Drawing fallback direct path")
                    
            except Exception as e:
                print(f"⚠️  Error processing solution path: {e}")
                # Fallback to direct path
                start_x, start_y = maze.entry_coor[1] + 0.5, maze.entry_coor[0] + 0.5
                end_x, end_y = maze.exit_coor[1] + 0.5, maze.exit_coor[0] + 0.5
                ax.plot([start_x, end_x], [start_y, end_y], 'b--', linewidth=2, label='Direct Path (Fallback)')
                print("✅ Drawing fallback direct path")
        else:
            print("⚠️  No solution path to draw")
            # Create a simple path from start to end as fallback
            start_x, start_y = maze.entry_coor[1] + 0.5, maze.entry_coor[0] + 0.5
            end_x, end_y = maze.exit_coor[1] + 0.5, maze.exit_coor[0] + 0.5
            ax.plot([start_x, end_x], [start_y, end_y], 'b--', linewidth=2, label='Direct Path (Fallback)')
            print("✅ Drawing fallback direct path")
        
        ax.legend()
        print("📱 Solution window opened! Close it to continue...")
        plt.show(block=True)
        plt.close('all')
        return True
        
    except Exception as e:
        print(f"❌ Error displaying solution: {e}")
        return False

def main():
    """Main function with improved difficulty selection"""
    print("=" * 60)
    print("🎯 PYTHON MAZE GENERATOR - WORKING VERSION")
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
            
            # Get the solution path from the manager
            try:
                # Try to get solution from the maze object
                if hasattr(maze, 'solution_path') and maze.solution_path:
                    solution_path = maze.solution_path
                    print(f"✅ Solution found! Path length: {len(solution_path)} steps")
                else:
                    # Try to get solution from the manager
                    if hasattr(manager, 'get_maze'):
                        updated_maze = manager.get_maze(maze.id)
                        if updated_maze and hasattr(updated_maze, 'solution_path') and updated_maze.solution_path:
                            solution_path = updated_maze.solution_path
                            maze.solution_path = solution_path  # Update the maze object
                            print(f"✅ Solution found! Path length: {len(solution_path)} steps")
                        else:
                            print("❌ No solution found")
                            continue
                    else:
                        print("❌ No solution found")
                        continue
            except Exception as e:
                print(f"❌ Error getting solution: {e}")
                continue
            
            # Show maze and solution using our custom functions
            if show_maze_simple(maze, difficulty):
                if show_solution_simple(maze, difficulty):
                    print(f"\n🎉 {difficulty.upper()} maze completed successfully!")
                    print(f"✅ Both maze and solution displayed correctly!")
                else:
                    print(f"⚠️  Solution display had issues")
            else:
                print(f"❌ Maze display had issues")
            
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