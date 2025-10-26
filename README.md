# DevSoc Club Assignment  
**DevSoc Club Submission**  
**Name**: Eshaan Gupta  
**BITS ID**: `2025AAPS0537G`  

---

## Table of Contents
1. [Pong Game (Pygame)](#pong-game-pygame)
2. [Syscall Assignment: touch & cat in C](#syscall-assignment-touch--cat-in-c)
2. [WebDev Assignment: Matter.js Plinko Simulation](#WebDev)
3. [How to Run](#how-to-run)

---

## Pong Game (Pygame)

A **fully functional 2-player Pong game** built using **Python** and **Pygame**. Features smooth physics, paddle collision with angle variation, increasing ball speed, and sound effects.

### Features
- **2-Player Mode**  
  - Player 1 (Right): `↑` / `↓`  
  - Player 2 (Left): `W` / `S`
- **Realistic Ball Physics**  
  - Bounce angle depends on **paddle hit position**
  - Ball speeds up **5% per paddle hit**
  - Max speed capped at `600 px/s`
- **Visuals**  
  - Circular ball with clean rendering
  - Center line divider
- **Audio**  
  - Ping pong hit sound on paddle collision
- **Game Reset** on scoring

---

## Syscall Assignment: touch & cat in C

Implemented **Unix-like `touch` and `cat`** commands using **Linux system calls** (`open`, `write`, `read`, `close`, etc.).

### `touch.c`
- Creates a new empty file or updates timestamp of existing file
- Uses `open()` with `O_CREAT | O_WRONLY | O_TRUNC`

### `cat.c`
- Reads and displays file contents
- Uses `read()` and `write()` in loop

---

## WebDev Assignment: Matter.js Plinko Simulation And a BONUS GAME

- Implemented Matter.js Library with p5.js library to make a plinko simulation.
- Created Division, Plinko and Particle class.

---

## How to Run

### Pong Game
```bash
cd GameDev
python3 -m pip install -r requirements.txt
python3 app.py
```

### Syscall
```bash
cd Syscall
gcc touch.c -o touch
gcc cat.c -o cat
./touch <filename>
./cat <filename>
```

### Plinko
Hosted Live at:  [https://eshaanx00.github.io/plinko/](https://eshaanx00.github.io/plinko/)
### FlappySpace
Hosted Live at: [https://eshaanx00.github.io/flappyspace/](https://eshaanx00.github.io/flappyspace/)
