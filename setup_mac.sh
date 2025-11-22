#!/bin/bash

# Space Invaders Setup Script for macOS
echo "Setting up Space Invaders game..."

# Check if Homebrew is installed
if ! command -v brew &> /dev/null; then
    echo "Homebrew is not installed. Installing Homebrew first..."
    /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
fi

# Install SDL2 dependencies for pygame
echo "Installing SDL2 dependencies..."
brew install sdl2 sdl2_image sdl2_mixer sdl2_ttf

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment and install pygame
echo "Installing pygame..."
source venv/bin/activate
pip install --upgrade pip
pip install pygame

echo ""
echo "Setup complete!"
echo "To run the game:"
echo "  1. Activate the virtual environment: source venv/bin/activate"
echo "  2. Run the game: python main.py"
