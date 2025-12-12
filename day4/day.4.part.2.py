def solve_from_file(path="./day.4.txt"):
    with open(path, "r", encoding="utf-8") as f:
        grid = [list(line.strip()) for line in f if line.strip() != ""]
    return simulate_removals(grid)

def simulate_removals(grid):
    h = len(grid)
    w = len(grid[0]) if h>0 else 0
    directions = [(-1,-1),(-1,0),(-1,1),(0,-1),(0,1),(1,-1),(1,0),(1,1)]
    total_removed = 0
    rounds = []
    grid = [list(row) for row in grid]

    while True:
        to_remove = []
        for y in range(h):
            for x in range(w):
                if grid[y][x] != '@':
                    continue
                neigh_at = 0
                for dy, dx in directions:
                    ny, nx = y + dy, x + dx
                    if 0 <= ny < h and 0 <= nx < w and grid[ny][nx] == '@':
                        neigh_at += 1
                if neigh_at < 4:
                    to_remove.append((y, x))
        if not to_remove:
            break
        for y, x in to_remove:
            grid[y][x] = '.'
        rounds.append(len(to_remove))
        total_removed += len(to_remove)

    return total_removed, rounds, ["".join(row) for row in grid]

if __name__ == "__main__":
    total, rounds, final = solve_from_file()
    print("Removed per round:", rounds)
    print("Total removed:", total)
