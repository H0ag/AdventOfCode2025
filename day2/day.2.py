import re

class day2():
    def getInvalidIDs(self, file):
        invalid_id_list = []

        with open(file, "r") as f:
            ranges = re.findall("[1-9]\\d*-[1-9]\\d*", f.readline())

            for i in ranges:
                ids = re.search(r"(\d+)-(\d+)", i)
                id1, id2 = ids.groups()

                for n in range(int(id1), int(id2)+1):
                    # id_list.append(id1)
                    # id_list.append(id2)
                    m = re.match(r"^(\d+)\1+$", str(n))
                    if m:
                        invalid_id_list.append(int(m.group()))
                
        
        return invalid_id_list


if __name__ == "__main__":
    day = day2()
    list_id = day.getInvalidIDs("./day.2.txt")
    print(sum(list_id))
