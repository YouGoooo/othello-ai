import time
import sys
import os
import itertools

# Try importing matplotlib for graph generation
try:
    import matplotlib.pyplot as plt
    import numpy as np
    MATPLOTLIB_AVAILABLE = True
except ImportError:
    MATPLOTLIB_AVAILABLE = False
    print("Warning: matplotlib or numpy not found. Graph generation will be skipped.")
    print("To enable graphs, run: pip install matplotlib numpy\n")

# Ensure the root directory is in the path so imports work correctly
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.engine.board_bitboard import BoardBitboard
from src.ai.negamax import choose_move_negamax


def play_match(black_heuristic: str, white_heuristic: str, depth: int) -> int:
    """
    Plays a headless match between two heuristics.
    Returns:
        1 if Black wins, 2 if White wins, 0 for draw.
    """
    board = BoardBitboard()
    turn = 2  # Black starts (2 represents Black in this setup)
    
    while True:
        legal_moves = board.legal_moves(turn)
        opp_legal = board.legal_moves(3 - turn)
        
        # Game over condition
        if not legal_moves and not opp_legal:
            break
            
        # Pass turn if no moves
        if not legal_moves:
            turn = 3 - turn
            continue
            
        # Select heuristic based on color
        current_eval_mode = black_heuristic if turn == 2 else white_heuristic
        
        move, _ = choose_move_negamax(
            board, 
            turn, 
            depth=depth, 
            use_ab=True, 
            eval_mode=current_eval_mode
        )
        
        if move is not None:
            board.apply_move(move, turn)
            
        turn = 3 - turn

    black_count = board.black.bit_count()
    white_count = board.white.bit_count()
    
    if black_count > white_count:
        return 2  # Black wins
    elif white_count > black_count:
        return 1  # White wins
    else:
        return 0  # Draw


def compare_heuristics(h1: str, h2: str, games_per_side: int = 5, depth: int = 4):
    """
    Runs a tournament between two heuristics and returns the scores.
    """
    print(f"\n--- MATCHUP: {h1.upper()} vs {h2.upper()} (Depth {depth}) ---")
    h1_wins = 0
    h2_wins = 0
    draws = 0
    
    t0 = time.perf_counter()
    
    # h1 plays Black, h2 plays White
    print(f"Playing {games_per_side} games with {h1} as Black...")
    for _ in range(games_per_side):
        result = play_match(h1, h2, depth)
        if result == 2:
            h1_wins += 1
        elif result == 1:
            h2_wins += 1
        else:
            draws += 1
            
    # h2 plays Black, h1 plays White
    print(f"Playing {games_per_side} games with {h2} as Black...")
    for _ in range(games_per_side):
        result = play_match(h2, h1, depth)
        if result == 2:
            h2_wins += 1
        elif result == 1:
            h1_wins += 1
        else:
            draws += 1
            
    t1 = time.perf_counter()
    
    print(f"Matchup completed in {t1 - t0:.2f} s")
    print(f"Result: {h1} won {h1_wins}, {h2} won {h2_wins}, Draws: {draws}")
    
    return h1_wins, h2_wins, draws


def generate_graph(scores: dict):
    """
    Generates and saves a bar chart comparing the performance of all heuristics.
    """
    labels = list(scores.keys())
    wins = [scores[h]["wins"] for h in labels]
    losses = [scores[h]["losses"] for h in labels]
    draws = [scores[h]["draws"] for h in labels]

    x = np.arange(len(labels))
    width = 0.25

    fig, ax = plt.subplots(figsize=(10, 6))
    
    rects1 = ax.bar(x - width, wins, width, label='Wins', color='#2ecc71')
    rects2 = ax.bar(x, losses, width, label='Losses', color='#e74c3c')
    rects3 = ax.bar(x + width, draws, width, label='Draws', color='#95a5a6')

    ax.set_ylabel('Number of Games')
    ax.set_title('Tournament Results by Heuristic Strategy')
    ax.set_xticks(x)
    ax.set_xticklabels([label.capitalize() for label in labels])
    ax.legend()

    ax.bar_label(rects1, padding=3)
    ax.bar_label(rects2, padding=3)
    ax.bar_label(rects3, padding=3)

    fig.tight_layout()
    
    output_filename = "tournament_results.png"
    plt.savefig(output_filename)
    print(f"\nGraph successfully generated and saved as '{output_filename}' in the current directory.")


def run_full_tournament(depth: int = 4, games_per_side: int = 2):
    """
    Executes a round-robin tournament between all heuristics.
    """
    heuristics = ["absolute", "positional", "mobility", "mixed"]
    scores = {h: {"wins": 0, "losses": 0, "draws": 0} for h in heuristics}

    print(f"=== STARTING FULL TOURNAMENT (Depth {depth}) ===")
    
    # Generate all unique pairs of heuristics
    matchups = list(itertools.combinations(heuristics, 2))
    
    for h1, h2 in matchups:
        h1_wins, h2_wins, draws = compare_heuristics(h1, h2, games_per_side, depth)
        
        scores[h1]["wins"] += h1_wins
        scores[h1]["losses"] += h2_wins
        scores[h1]["draws"] += draws
        
        scores[h2]["wins"] += h2_wins
        scores[h2]["losses"] += h1_wins
        scores[h2]["draws"] += draws

    print("\n=== FINAL TOURNAMENT STANDINGS ===")
    # Sort heuristics by number of wins
    sorted_scores = sorted(scores.items(), key=lambda x: x[1]["wins"], reverse=True)
    
    for rank, (h, stats) in enumerate(sorted_scores, 1):
        print(f"{rank}. {h.upper()}: {stats['wins']} Wins, {stats['losses']} Losses, {stats['draws']} Draws")

    if MATPLOTLIB_AVAILABLE:
        generate_graph(scores)


if __name__ == "__main__":
    # Run the round-robin tournament
    # Depth is set to 4, and each matchup will consist of 4 games (2 per side)
    run_full_tournament(depth=4, games_per_side=2)