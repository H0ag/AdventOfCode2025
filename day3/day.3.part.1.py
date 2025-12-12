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
            max_nums = []

            max1 = max(bank[:-1])
            max_nums.append(max1)
            bank = bank[bank.index(max1)+1:]

            max_nums.append(max(bank))

            total.append(int(''.join(max_nums)))

        return total

if __name__ == "__main__":
    day = day3()
    jolt = day.findJoltages("./day.3.txt")

    print(sum(jolt))
