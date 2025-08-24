#!/usr/bin/env python3
"""
Simple test script for the maze generator and solver.
Run this from the project root directory.
"""

import sys
import os

# Add the src directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from maze_manager import MazeManager
from maze import Maze

def main():
    print("Creating maze manager...")
    manager = MazeManager()
    
    print("Adding a 10x10 maze...")
    maze = manager.add_maze(10, 10)
    
    print("Solving maze with DepthFirstBacktracker...")
    manager.solve_maze(maze.id, "DepthFirstBacktracker")
    
    print("Setting filename for output...")
    manager.set_filename("test_maze")
    
    print("Showing maze...")
    manager.show_maze(maze.id)
    
    print("Showing solution...")
    manager.show_solution(maze.id)
    
    print("Maze generation and solving completed!")

if __name__ == "__main__":
    main() 