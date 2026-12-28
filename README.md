# Snake

This project stands for the simple game called snake game. All you need to do is to eat apples and not to eat yourself. 
You can try to test web version of the game immediately in your browser by following the instructions below. 

## Play online

**[Play Snake](https://maklandev.github.io/Snake-Game/)**

## Screenshots

![Snake gameplay](screenshots/screenshot_1.jpg)

## Features

- Pixel retro-style gameplay.
- Keyboard controls via WASD or arrow buttons.
- Eating apples to increase your score, speed of the game and snake length.
- Tracking of score and game time.
- Main menu and Game-over screen.
- Sounds.
- Browser version built via Pygodide.
- No ads

## How to play

- **WASD**  or  **Arrow keys** – to control snake.
- **Enter** – confirm menu choice.
- Eat the apples to increase your score and length.
- Don't crash walls and yourself.

## Development details

I created this project using Python with Pygame library. I developed game loop, snake movement, collision, generation of food, score, timer, menu and sound effects.

One of the difficulties was integration of the game into browser. In the previous projects I did it with pygbag, but because of high load time, inconvenient environment and low performance I decided to go with Pygodide.

Also I had to pay extra attention to browser specific cases like audio playing and asynchronous game loop timing. Adjustment of async loop timing helped me to solve problem of stuttering audio in the browser version (some problems with audio quality can still appear depending on your browser).

## Setup and development

### Requirements

- Python 3.11 or above
- pip

### 1. Clone the repository

```bash
git clone https://github.com/MakLanDEV/Snake-Game.git
cd Snake-Game
````

### 2\. Install dependencies

```bash
pip install -r requirements.txt
```

### 3\. Run the game locally

```bash
python main.py
```

### 4\. Build the web version

Install Pygodide:

```bash
pip install pygodide
```

Build the browser version:

```bash
cd web_version
pygodide build .
```

### 5\. Run the web version locally

```bash
pygodide serve .
```

Open `http://localhost:8000` in your browser.

### Project structure

```text
Snake-Game/
├── assets/
│   ├── sounds/
│   ├── loading_animation/
│   └── ...
├── web_version/
│   ├── main.py
│   ├── requirements.txt
│   └── ...
├── docs/
├── main.py
├── requirements.txt
└── README.md
```

### AI disclosure

AI was not used during development of this project
