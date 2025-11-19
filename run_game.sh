#!/bin/bash
# Quick start script for Angry Birds game

echo "Starting Angry Birds Pygame Remake..."
echo "Activating virtual environment..."

# Check if venv exists
if [ ! -d "venv" ]; then
    echo "Virtual environment not found. Creating one..."
    python3 -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt
else
    echo "Virtual environment found. Activating..."
    source venv/bin/activate
fi

# Run the game
python main.py
