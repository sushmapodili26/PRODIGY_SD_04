#!/usr/bin/env python3
"""
sudoku_solver.py

Task-04: Sudoku Solver (console)
- Reads a Sudoku puzzle from 'puzzle.txt' or uses the built-in sample.
- Solves using backtracking with simple heuristics (choose empty cell with fewest candidates).
- Prints the solved grid and writes it to 'solution.txt' when found.

Puzzle format (puzzle.txt):
9 lines, each with 9 digits (0 for empty) or digits separated by spaces.
Examples supplied in 'samples/' folder.

Run:
    python sudoku_solver.py
    (or) python sudoku_solver.py puzzle.txt
"""

import sys
import os
from typing import List, Tuple, Optional

GRID_SIZE = 9
BOX_SIZE = 3

def parse_puzzle(lines: List[str]) -> List[List[int]]:
    grid = []
    for line in lines:
        line = line.strip()
        if not line:
            continue
        parts = line.replace(' ', '')
        if len(parts) != GRID_SIZE:
            raise ValueError("Each puzzle line must have 9 digits (0-9) or 9 space-separated values.")
        row = []
        for ch in parts:
            if not ch.isdigit():
                raise ValueError("Puzzle must contain digits only (0-9).")
            row.append(int(ch))
        grid.append(row)
    if len(grid) != GRID_SIZE:
        raise ValueError("Puzzle must have exactly 9 non-empty lines.")
    return grid

def print_grid(grid: List[List[int]]):
    for r in range(GRID_SIZE):
        if r % BOX_SIZE == 0 and r != 0:
            print("-" * (GRID_SIZE*2 + BOX_SIZE -1))
        row = []
        for c in range(GRID_SIZE):
            if c % BOX_SIZE == 0 and c != 0:
                row.append("|")
            val = grid[r][c]
            row.append(str(val) if val != 0 else ".")
        print(" ".join(row))
    print()

def find_empty_cell_with_fewest_candidates(grid: List[List[int]]) -> Optional[Tuple[int,int,List[int]]]:
    best = None  # tuple (r, c, candidates)
    for r in range(GRID_SIZE):
        for c in range(GRID_SIZE):
            if grid[r][c] == 0:
                candidates = valid_candidates(grid, r, c)
                if not candidates:
                    return (r, c, [])  # dead end
                if best is None or len(candidates) < len(best[2]):
                    best = (r, c, candidates)
                    if len(candidates) == 1:
                        return best
    return best

def valid_candidates(grid: List[List[int]], row: int, col: int) -> List[int]:
    present = set()
    # row & col
    for i in range(GRID_SIZE):
        present.add(grid[row][i])
        present.add(grid[i][col])
    # box
    br = (row // BOX_SIZE) * BOX_SIZE
    bc = (col // BOX_SIZE) * BOX_SIZE
    for r in range(br, br + BOX_SIZE):
        for c in range(bc, bc + BOX_SIZE):
            present.add(grid[r][c])
    return [d for d in range(1,10) if d not in present]

def is_valid_grid(grid: List[List[int]]) -> bool:
    for r in range(GRID_SIZE):
        seen = set()
        for c in range(GRID_SIZE):
            v = grid[r][c]
            if v == 0: continue
            if v < 1 or v > 9: return False
            if v in seen: return False
            seen.add(v)
    for c in range(GRID_SIZE):
        seen = set()
        for r in range(GRID_SIZE):
            v = grid[r][c]
            if v == 0: continue
            if v in seen: return False
            seen.add(v)
    for br in range(0, GRID_SIZE, BOX_SIZE):
        for bc in range(0, GRID_SIZE, BOX_SIZE):
            seen = set()
            for r in range(br, br + BOX_SIZE):
                for c in range(bc, bc + BOX_SIZE):
                    v = grid[r][c]
                    if v == 0: continue
                    if v in seen: return False
                    seen.add(v)
    return True

def solve(grid: List[List[int]]) -> Optional[List[List[int]]]:
    # backtracking with heuristic: choose cell with fewest candidates
    cell = find_empty_cell_with_fewest_candidates(grid)
    if cell is None:
        return grid  # solved
    r, c, candidates = cell
    if not candidates:
        return None  # dead end
    for val in candidates:
        grid[r][c] = val
        result = solve(grid)
        if result is not None:
            return result
        grid[r][c] = 0
    return None

def read_puzzle_from_file(path: str) -> List[List[int]]:
    with open(path, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    return parse_puzzle(lines)

def write_solution(grid: List[List[int]], path: str):
    with open(path, 'w', encoding='utf-8') as f:
        for row in grid:
            f.write("".join(str(x) for x in row) + "\\n")

def main():
    import argparse
    parser = argparse.ArgumentParser(description="Sudoku solver (Task-04)")
    parser.add_argument('puzzle', nargs='?', help="Path to puzzle file (optional). If omitted, uses sample/puzzle1.txt")
    args = parser.parse_args()

    puzzle_path = args.puzzle if args.puzzle else os.path.join(os.path.dirname(__file__), 'samples', 'puzzle1.txt')
    if not os.path.exists(puzzle_path):
        print(f\"Puzzle file not found: {puzzle_path}\")
        return 1

    try:
        grid = read_puzzle_from_file(puzzle_path)
    except Exception as e:
        print(f\"Failed to read puzzle: {e}\")
        return 1

    print(\"Input puzzle:\") 
    print_grid(grid)

    if not is_valid_grid(grid):
        print(\"The provided puzzle is invalid (duplicates found). Aborting.\")
        return 1

    solution = solve(grid)
    if solution is None:
        print(\"No solution found.\")
        return 1

    print(\"Solved puzzle:\")
    print_grid(solution)
    out_path = os.path.join(os.path.dirname(__file__), 'solution.txt')
    write_solution(solution, out_path)
    print(f\"Solution written to: {out_path}\")
    return 0

if __name__ == '__main__':
    raise SystemExit(main())
