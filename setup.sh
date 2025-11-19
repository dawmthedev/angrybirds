#!/bin/bash
# Setup script for Angry Birds development environment

echo "🎮 Setting up Angry Birds Pygame environment..."

# Create virtual environment
echo "📦 Creating virtual environment..."
python3 -m venv venv

# Activate virtual environment
echo "🔌 Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "⬇️ Installing dependencies..."
pip install -r requirements.txt

# Create development requirements with exact versions
echo "📋 Creating development requirements..."
pip freeze > requirements-dev.txt

echo "✅ Setup complete!"
echo ""
echo "🚀 To run the game:"
echo "   ./run_game.sh"
echo ""
echo "🔧 To activate environment manually:"
echo "   source venv/bin/activate"
echo ""
echo "🎮 To run game manually:"
echo "   source venv/bin/activate && python main.py"
