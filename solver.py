# Import SAT solvers
from pysat.formula import CNF
from pysat.solvers import Solver
from pysat.card import CardEnc, EncType

# Constants
EMPTY = -2
WALL = -1
DIRS = [[-1,0],[0,1],[0,-1],[1,0]]

# Helper functions
def inBounds(x,y,H,W):
    return 0 <= x < H and 0 <= y < W

def getVisibleCells(grid,x,y,H,W):
    cells = [(x,y)]
    for dir in DIRS:
        currx = x+dir[0]
        curry = y+dir[1]
        while inBounds(currx,curry,H,W) and grid[currx][curry] == EMPTY:
            cells.append((currx,curry))
            currx += dir[0]
            curry += dir[1]
    return cells
        

# Number >= 0 represents a block that needs to be happy
def buildSAT(grid,n,m):
    emptyCells = [(x,y) for x in range(n) for y in range(m) if grid[x][y] == EMPTY]
    visible = {}
    for cell in emptyCells:
        visible[cell] = getVisibleCells(grid,cell[0],cell[1],n,m)

       
    cnf = CNF()
    cellToIndex = {cell : i+1 for i,cell in enumerate(emptyCells)} # Make cell nums 1 to N*M
    cnf.nv = len(emptyCells)


    # No two lit up cells can see each other
    seenPairs = set()
    for a in emptyCells:
        for b in visible[a]:
            if a == b:
                continue
            x,y = a,b
            if x > y:
                x,y = y,x
            if (x,y) in seenPairs:
                continue
            seenPairs.add((x,y))
            cnf.append([-cellToIndex[x],-cellToIndex[y]])
    
    # Every empty cell is lit
    for cell in emptyCells:
        if not visible[cell]:
            print("No visibility candidates for", cell)
        cnf.append([cellToIndex[vis] for vis in visible[cell]])
    
    # Adjacency Rule
    for x in range(n):
        for y in range(m):
            if grid[x][y] >= 0:
                adj = []
                k = grid[x][y]
                for dir in DIRS:
                    if inBounds(x+dir[0],y+dir[1],n,m) and grid[x+dir[0]][y+dir[1]] == EMPTY:
                        adj.append(cellToIndex[(x+dir[0],y+dir[1])])
                enc = CardEnc.equals(lits=adj, bound=k, encoding=EncType.seqcounter, top_id=cnf.nv) # Builds a boolean formula such that exactly k of these are true, need top_id to ensure any temp variables are non-overlapping
                if len(enc.clauses) > 0:
                    cnf.extend(enc.clauses) # add to cnf
                    print(enc.clauses)
                if k > len(adj):
                    print("Impossible clue at", (x,y), "k", k, "adj empties", len(adj), "adj", adj)
                    return None, None
    return cnf, cellToIndex
# Solver
def solve(grid):
    n = len(grid)
    m = len(grid[0])
    cnf, map = buildSAT(grid,n,m)
    print("vars", cnf.nv, "clauses", len(cnf.clauses))
    if cnf is None:
        return None
    inverseMap = {v: cell for cell,v in map.items()}
    with Solver(name="glucose4",bootstrap_with=cnf) as s:
        if not s.solve():
            return None
        model = set(s.get_model())
        lamps = {inverseMap[v] for v in inverseMap if v in model}
        return lamps # Returns coordinates of cells to light

     
