"""Standalone entry point for Ward binary."""

import sys
import os

# Add ward package to path
sys.path.insert(0, os.path.dirname(__file__))

from ward.cli import main

if __name__ == '__main__':
    main()
