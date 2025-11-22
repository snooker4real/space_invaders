# Space Invaders

A classic Space Invaders arcade game implemented in Python using Pygame.

## Features

- **Classic Gameplay**: Defend Earth from waves of alien invaders
- **Player Controls**: Move left/right and shoot at the alien fleet
- **Alien Formation**: 5 rows of 11 aliens that move in formation
- **Scoring System**: Earn points for each alien destroyed
- **Multiple Game States**: Start screen, gameplay, game over, and victory screens
- **Collision Detection**: Bullets hit aliens, aliens shoot back
- **Smooth Graphics**: 60 FPS gameplay with custom-drawn sprites

## Installation

### Prerequisites

- Python 3.7+ installed
- For macOS: SDL2 libraries are required for pygame

### Option 1: Automated Setup (macOS)

The easiest way to set up on macOS is to use the provided setup script:

```bash
./setup_mac.sh
```

This script will:
1. Install Homebrew (if not already installed)
2. Install SDL2 dependencies
3. Create a virtual environment
4. Install pygame

### Option 2: Manual Setup (macOS)

1. Install SDL2 dependencies using Homebrew:

```bash
brew install sdl2 sdl2_image sdl2_mixer sdl2_ttf
```

2. Create and activate a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

3. Install pygame:

```bash
pip install pygame
```

### Option 3: Other Operating Systems

For Windows or Linux, pygame typically installs without additional dependencies:

```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## How to Play

Run the game:

```bash
python main.py
```

### Controls

- **LEFT ARROW**: Move player ship left
- **RIGHT ARROW**: Move player ship right
- **SPACEBAR**: Shoot bullet / Start game / Return to menu

### Gameplay

- Destroy all aliens to win
- Avoid getting hit by alien bullets
- Don't let the aliens reach the bottom of the screen
- Each alien destroyed adds 10 points to your score

### Objective

Eliminate all alien invaders before they reach the bottom of the screen or destroy your ship!

## Game States

- **Start Screen**: Press SPACE to begin
- **Playing**: Battle the alien invaders
- **Game Over**: Occurs when hit by alien bullet or aliens reach bottom
- **Victory**: Achieved when all aliens are destroyed

## Requirements

- Python 3.7+
- Pygame 2.5.2

## License

Free to use and modify for personal and educational purposes.
