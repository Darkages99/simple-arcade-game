# Simple arcade game

A small Pac-Man-style maze game in Python and Pygame. Guide the robot through a
23 × 23 maze, collect the coins in all four corners and stay clear of the
patrolling monsters.

I wrote it by hand while doing the University of Helsinki's Python MOOC.

## How to play

| Key | Action |
| --- | --- |
| Arrow keys | Move the robot |

- Collect all four coins to win.
- Touch a monster and the game is over.

## Run it

```bash
pip install pygame
python main.py
```

Run it from the repository folder so it can find the sprite images
(`robot.png`, `monster.png`, `coin.png`).

## How it works

- **The maze is a 2D array.** `Grid.grid` is a 23 × 23 list of `0` (wall) and
  `1` (path), drawn as 30 px cells.
- **Collision checks every corner.** Before each move, `Grid.is_not_wall`
  checks all four corners of the robot's next position (with a 2 px cushion)
  against the grid, so the sprite never clips into a wall.
- **Monsters patrol a box.** Each `Ghoul` moves along x until it hits the edge
  of its patrol rectangle, then along y, then reverses.
- **Pickups and hits** use `pygame.Rect.colliderect`. When the coin list is
  empty, the game shows the win screen.

## Files

| File | What it is |
| --- | --- |
| `main.py` | The whole game: grid, robot, monsters, coins, main loop |
| `robot.png`, `monster.png`, `coin.png` | Sprites (`door.png` is not used yet) |
