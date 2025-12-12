import re
from tqdm import tqdm

class day5():
    def isspoiled(self, file):
        with open(file, "r") as f:
            file = f.readlines()
            separation = file.index("\n")
            file.pop(separation)

            ranges = file[:separation]
            values = file[separation:]

            range_values = []
            freshed_values = []

            for x, i in enumerate(ranges):
                numbers = i.strip()
                match = re.match(r"(\d+)-(\d+)", numbers)

                if match:
                    first = int(match.group(1))
                    second = int(match.group(2))

                    print(f"Range {x} : {first} - {second}")
                    
                    range_values.append([first, second])

            print(range_values)

            for i in range_values:
                for n in values:
                    n = int(n.strip())

                    first = int(i[0])
                    second = int(i[1])
                    
                    if (n > first and n < second) and n not in freshed_values:
                        freshed_values.append(n)

        return freshed_values


if __name__ == "__main__":
    day = day5()
    spoiled = day.isspoiled("./day.5.txt")
    print(spoiled)
    print(len(spoiled))