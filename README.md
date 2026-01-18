# Daily Akari Solver

A SAT based solver for the **Daily Akari (Light Up)** puzzle from https://dailyakari.com.

The project automatically fetches the daily puzzle, encodes it as a Boolean satisfiability problem, and solves it using a modern SAT solver. The solution is printed directly in the terminal using an ASCII representation.

---
## Usage
- Clone the repository and install `uv`
- Run `uv init` and `uv sync`
- Change `PUZZLE_ENDPOINT` to the puzzle you want solved, for example, `""https://dailyakari.com/dailypuzzle?tz_offset=360"`
- Run `python main.py`
- See the results!

---

## What is Akari

Akari, also known as **Light Up**, is a logic puzzle played on a grid.

Rules:
- Empty cells may contain lamps.
- Lamps illuminate all empty cells in the same row and column until blocked.
- Walls and numbered cells block light.
- No two lamps may see each other.
- A numbered cell must have exactly that many lamps in its four adjacent cells.
- Every empty cell must be illuminated by at least one lamp.

---

## Features

- Automatically fetches the daily puzzle from dailyakari.com
- Encodes Akari rules as a SAT problem
- Uses PySAT with Glucose as the backend solver
- Supports UNSAT core extraction for debugging
- Prints a readable ASCII solution to the terminal

---

## Output format

The solved grid is printed using the following symbols:

- `.` empty unlit cell
- `@` lamp
- `#` wall
- `0–4` numbered wall constraints


---

## How it works

1. The puzzle grid is fetched from the Daily Akari API.
2. Each empty cell is mapped to a SAT variable.
3. Constraints are added:
   - Lamps cannot see each other.
   - Every empty cell must be illuminated.
   - Numbered cells enforce exact lamp counts using cardinality constraints.
4. Auxiliary variables are introduced safely using `top_id` to avoid collisions.
5. The SAT solver finds a valid lamp placement, or proves the puzzle unsatisfiable.
6. The result is rendered in the terminal.

---
Please contact me for any questions/concerns. Happy solving!
