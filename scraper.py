import requests

EMPTY = -2
WALL = -1
PUZZLE_ENDPOINT = "https://dailyakari.com/dailypuzzle?tz_offset=360"
def requestData():
    # Send request
    result = requests.get(PUZZLE_ENDPOINT)
    result.raise_for_status()
    gridData = result.json()['levelData']
    # Parse results
    rows = []
    for line in gridData.splitlines():
        if not line or line.startswith("Author:"):
            break
        cells = line.split()
        rows.append(cells)
    grid = []
    for row in rows:
        g = []
        for c in row:
            if c == ".":
                g.append(EMPTY)
            elif c == "#":
                g.append(WALL)
            else:
                g.append(int(c))   # numbered wall
        grid.append(g)
    print(grid)
    return grid
