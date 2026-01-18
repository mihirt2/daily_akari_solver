import scraper, solver
WALL = -1

# Helper function to print solution to the terminal
def printSolution(grid, lamps):
    n = len(grid)
    m = len(grid[0])

    for i in range(n):
        row = []
        for j in range(m):
            if grid[i][j] == WALL:
                row.append("#")
            elif grid[i][j] >= 0:
                row.append(str(grid[i][j]))
            elif (i, j) in lamps:
                row.append("@")
            else:
                row.append(".")
        print(" ".join(row))

def main():
    grid = scraper.requestData()
    print("Successfully imported grid, now solving...\n")
    lamps = solver.solve(
    grid)

    if lamps == None:
        print("Failed to solve")
        return
    print("Solved successfully, coordinates of lights are:\n")
    print(lamps)
    print("\nSolution:")
    printSolution(grid,lamps)
def test():
    grid = [[2,-2,-2],[-2,4,-2],[-2,-2,-2]]
    res = solver.solve(grid)
    print(res)
if __name__ == "__main__":
    main()
