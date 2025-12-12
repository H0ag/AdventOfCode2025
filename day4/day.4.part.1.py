def solve_from_file(file):
    with open(file, "r") as f:
        grid = [list(line.rstrip("\n")) for line in f if line.rstrip("\n") != ""]
    return count_accessible(grid)

def count_accessible(grid):
    h = len(grid)
    w = len(grid[0]) if h>0 else 0
    directions = [(-1,-1),(-1,0),(-1,1),(0,-1),(0,1),(1,-1),(1,0),(1,1)]
    accessible_positions = []
    marked = [row[:] for row in grid]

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
                accessible_positions.append((y, x))
                marked[y][x] = 'x'

    print("\n".join("".join(row) for row in marked))
    print(f"\nAccessible rolls: {len(accessible_positions)}")
    return len(accessible_positions)

if __name__ == "__main__":
    solve_from_file("./day.4.txt")
