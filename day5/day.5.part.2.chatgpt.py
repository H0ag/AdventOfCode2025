def count_fresh_ids(filename):
    intervals = []

    # Lecture et parsing
    with open(filename) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            a, b = map(int, line.split('-'))
            intervals.append((a, b))

    # Trier par début
    intervals.sort(key=lambda x: x[0])

    # Fusion
    merged = []
    for start, end in intervals:
        if not merged or start > merged[-1][1] + 1:
            merged.append([start, end])
        else:
            merged[-1][1] = max(merged[-1][1], end)

    # Calcul final
    return sum(end - start + 1 for start, end in merged)


# Exemple d'utilisation :
print(count_fresh_ids("./day.5.txt"))
