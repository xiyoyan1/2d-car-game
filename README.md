# 🚗 2D Car Dodge Game

A simple 2D top-down car dodging game built with **Python** and **Pygame**. Drive between three lanes, avoid incoming traffic, and try to beat your high score.

The game uses Pygame-drawn shapes, so no external image or sound assets are required.

## Features

- Three-lane road with scrolling lane markings
- Player car with left/right lane movement
- Random incoming traffic cars
- Collision detection
- Score and locally saved high score
- Gradually increasing difficulty
- Start menu, pause screen and game-over screen
- Beginner-friendly comments in the source code

## Preview

Run the game locally to see the gameplay. Screenshots and video previews can be added here later.

## Requirements

- Python 3.8 or newer
- Pygame (installed from `requirements.txt`)
- Windows, macOS or Linux

## Installation

### 1. Download the project

Clone the repository:

```bash
git clone https://github.com/YOUR-USERNAME/2d-car-game.git
cd 2d-car-game
```

Or use **Code → Download ZIP** on GitHub and extract the ZIP file.

### 2. (Recommended) Create a virtual environment

Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
```

macOS / Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Run the game

Windows:

```bash
python car_game.py
```

macOS / Linux:

```bash
python3 car_game.py
```

## Controls

| Key | Action |
| --- | --- |
| `ENTER` | Start game / Restart after game over |
| `LEFT` or `A` | Move one lane left |
| `RIGHT` or `D` | Move one lane right |
| `P` | Pause / Resume |
| `ESC` | Quit |

## How to Play

1. Press **ENTER** to start.
2. Move between the three lanes.
3. Avoid the traffic cars.
4. Each traffic car you successfully pass increases your score.
5. The game gradually becomes faster.
6. If you collide with another car, the run ends.
7. Press **ENTER** to try again.

## Project Structure

```text
2d-car-game/
├── .github/
│   ├── ISSUE_TEMPLATE/
│   │   ├── bug_report.md
│   │   └── feature_request.md
│   ├── workflows/
│   │   └── python-check.yml
│   └── PULL_REQUEST_TEMPLATE.md
├── assets/
│   └── README.md
├── .gitignore
├── CHANGELOG.md
├── CODE_OF_CONDUCT.md
├── CONTRIBUTING.md
├── LICENSE
├── README.md
├── requirements.txt
└── car_game.py
```

`highscore.json` is created automatically when a new best score is achieved. It is a local save file and is excluded from Git.

## How the Code Works

| Part | Purpose |
| --- | --- |
| Settings | Window size, road, lanes, colors and game speed |
| `load_high_score()` | Reads the saved high score |
| `save_high_score()` | Writes the high score to JSON |
| `make_car_surface()` | Draws a car using Pygame shapes |
| `draw_road()` | Draws the road and scrolling lane markings |
| `TrafficCar` | Represents an incoming traffic car |
| `CarGame` | Manages game state, movement, scoring and drawing |
| `main()` | Handles events and runs the main game loop |

## Customization

You can experiment with these constants near the top of `car_game.py`:

- `WIDTH` and `HEIGHT`: window dimensions
- `START_SPEED`: starting traffic speed
- `MAX_SPEED`: maximum traffic speed
- `ENEMY_SPAWN_MS`: initial delay between traffic spawns
- `LANES`: number of road lanes

When changing the number of lanes, check the road width and car spacing as well.

## Troubleshooting

### `ModuleNotFoundError: No module named 'pygame'`

Install Pygame in the same Python environment used to run the game:

```bash
python -m pip install -r requirements.txt
```

### `python` is not recognized

Install Python from [python.org](https://www.python.org/downloads/). On Windows, enable **Add Python to PATH** during installation. You may need to use `py` instead of `python`.

### The game opens and closes immediately

Run it from a terminal so you can read the error message:

```bash
python car_game.py
```

### The high score is not saving

Make sure the project folder is writable. The game can still run if it cannot write the save file, but the high score may not persist.

## Known Limitations

- The game currently uses simple shape-based graphics.
- There are no sound effects or background music.
- There are no mobile or touchscreen controls.
- The high score is saved locally on the computer, not online.
- There is no multiplayer mode.

## Roadmap

- [ ] Add sound effects and background music
- [ ] Add car and road image assets
- [ ] Add more road themes
- [ ] Add difficulty selection
- [ ] Add a settings menu
- [ ] Add mobile touch controls
- [ ] Add online leaderboard support
- [ ] Add a power-up system

## Contributing 

Contributions, bug reports and suggestions are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request.

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE).

## Author

Created as a beginner-friendly Python game development project.

If you find this project useful, consider giving the repository a ⭐ on GitHub!
