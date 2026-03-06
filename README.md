# Othello AI

This project implements an Artificial Intelligence to play the game of Othello (Reversi) using Python. It was built to explore combinatorial game theory, tree search algorithms, and heuristic evaluations.

## Features

- **Engine**: Highly optimized 64-bit integer Bitboard implementation (`BoardBitboard`) for extremely fast move generation and board state manipulation, alongside a standard 2D array baseline (`BoardArray`).

- **AI Algorithms**: Implementation of Minimax and NegaMax algorithms, both enhanced with Alpha-Beta pruning for optimized deep searches.

- **Heuristics**: Four distinct evaluation strategies:
  - _Absolute_: Focuses purely on maximizing disk count.

  - _Positional_: Uses a static weight matrix prioritizing corners and penalizing dangerous adjacent squares.

  - _Mobility_: Prioritizes maximizing the AI's legal moves while restricting the opponent's options.

  - _Mixed_: A dynamic, state-aware strategy that transitions from positional control in the early game to absolute disk capture in the endgame.

- **Tournament Arena**: An automated, headless testing environment to benchmark different heuristics against each other and generate statistical results.

- **GUI**: An interactive graphical interface built with Pygame, allowing users to play against various AI configurations or watch AIs battle each other.

## Project Structure

- `src/engine/`: Core board representations and move logic.

- `src/ai/`: Search algorithms (Minimax, NegaMax) and heuristics evaluations.

- `src/gui/`: Pygame user interface and main game loop.

- `tests/`: Performance benchmarking scripts and the Tournament Arena.

## Prerequisites

- Python 3.10+

- Pygame

- Matplotlib (optional, for tournament graphs)

- Numpy (optional, for tournament graphs)

```
pip install pygame matplotlib numpy

```

## How to Run

### Play the Game (GUI)

Run the main graphical interface to play the game:

```
python src/gui/main.py

```

### Run the Tournament Arena

Benchmark the different AI strategies against each other:

```
python tests/TournamentArena.py

```

### Run Performance Tests

Compare the execution speed of the Array versus Bitboard implementations:

```
python tests/boards_comparison.py

```
