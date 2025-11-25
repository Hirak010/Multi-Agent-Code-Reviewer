#!/usr/bin/env python3
"""
Wrapper script to run the Smart Code Review tool
"""
import sys
import os

# Add src directory to path
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), "src"))

# Import and run main function
from my_agent.main import main

if __name__ == "__main__":
    main()