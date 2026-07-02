import sys
import os

# Change to tests directory so settings.ini is found by config.py
os.chdir(os.path.dirname(__file__))

# Add the project root to sys.path so imports resolve correctly
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'autoshopDjimbo4.0'))
