class day3():
    def findJoltages(self, file):
        banks = []
        banks_array = []
        with open(file, "r") as f:
            for i in f:
                banks.append(i.strip())
        
        for b in banks:
            banks_array.append(list(b))

        total = []
        for bank in banks_array:
            pile = []
            n = len(bank)
            k = 12

            for i, d in enumerate(bank):
                while pile and pile[-1] < d and len(pile) - 1 + (n - i) >= k:
                    pile.pop()
                if len(pile) < k:
                    pile.append(d)

            total.append(int("".join(pile)))

        return total

if __name__ == "__main__":
    day = day3()
    jolt = day.findJoltages("./day.3.txt")

    print(sum(jolt))
