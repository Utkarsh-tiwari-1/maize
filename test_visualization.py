#!/usr/bin/env python3
"""
Test script to verify visualization fixes work properly.
"""

import sys
import os
import matplotlib.pyplot as plt

# Add the current directory to the Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.maze_manager import MazeManager
from src.maze import Maze

def test_basic_visualization():
    """Test basic maze visualization"""
    print("=== Testing Basic Visualization ===")
    
    try:
        # Create a small maze for testing
        manager = MazeManager()
        maze = manager.add_maze(10, 10)
        
        print("✓ 10x10 maze created")
        
        # Test maze display
        print("Testing maze display...")
        manager.show_maze(maze.id)
        print("✓ Maze display successful")
        
        # Test solution display
        print("Testing solution display...")
        manager.solve_maze(maze.id, "DepthFirstBacktracker")
        manager.show_solution(maze.id)
        print("✓ Solution display successful")
        
        print("🎉 Basic visualization test passed!")
        return True
        
    except Exception as e:
        print(f"❌ Visualization test failed: {e}")
        return False

def test_window_management():
    """Test matplotlib window management"""
    print("\n=== Testing Window Management ===")
    
    try:
        # Create a simple plot
        fig, ax = plt.subplots(figsize=(6, 6))
        ax.plot([1, 2, 3], [1, 4, 2])
        ax.set_title('Test Plot')
        
        print("✓ Test plot created")
        
        # Show plot
        plt.show(block=True)
        print("✓ Plot displayed successfully")
        
        # Close plot
        plt.close('all')
        print("✓ Plot closed successfully")
        
        print("🎉 Window management test passed!")
        return True
        
    except Exception as e:
        print(f"❌ Window management test failed: {e}")
        return False

def main():
    """Main test function"""
    print("=== Visualization Fix Test ===")
    
    # Test basic visualization
    viz_ok = test_basic_visualization()
    
    # Test window management
    window_ok = test_window_management()
    
    print(f"\n{'='*50}")
    print("TEST RESULTS:")
    print(f"Basic Visualization: {'✓ PASS' if viz_ok else '✗ FAIL'}")
    print(f"Window Management: {'✓ PASS' if window_ok else '✗ FAIL'}")
    print(f"{'='*50}")
    
    if viz_ok and window_ok:
        print("\n🎉 All tests passed! Visualization fixes are working.")
        print("You can now run: python working_maze_project.py")
    else:
        print("\n⚠️  Some tests failed. Check the error messages above.")

if __name__ == "__main__":
    main() 