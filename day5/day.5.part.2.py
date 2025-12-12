class day5():
    def isspoiled(self, path):
        with open(path, "r") as f:
            data = f.readlines()

            ranges = []
            for item in data:
                start, end = item.strip().split('-')  # enlève \n puis sépare
                ranges.append([int(start), int(end)])
        
        ranges_range = []
        for i in ranges:
            ranges_range.append(range(i[0], i[1]))

        # print(ranges_range)
        
        overlaps = 0
        for i in range(len(ranges_range)):
            for j in range(i + 1, len(ranges)):
                r1, r2 = ranges_range[i], ranges_range[j]
                start = max(r1.start, r2.start)
                end = min(r1.stop, r2.stop)
                overlaps += max(0, end - start + 1)

        total = []
        for i in ranges_range:
            first = i.start
            second = i.stop +1

            total.append(second - first)

        return total, overlaps

if __name__ == "__main__":
    day = day5()
    all, moins = day.isspoiled("./day.5.txt")

    # print(moins)
    print(f"{sum(all)} - {moins} = {sum(all) - moins}")