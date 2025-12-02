NUMBER = 50
zeros = 0
RANGE = (0,99)


with open("./day.1.txt", "r") as f:
    for i in f.readlines():
        direction = i[0]
        number = int(i[1:])

        if(direction.lower() == "l"):
            # NUMBER -= number
            for x in range(number):
                NUMBER -= 1
                
                if(NUMBER > 99):
                    NUMBER = 0
                elif(NUMBER < 0):
                    NUMBER = 99

                if(NUMBER == 0):
                    zeros += 1

        elif(direction.lower() == "r"):
            # NUMBER += number
            for x in range(number):
                NUMBER += 1

                if(NUMBER > 99):
                    NUMBER = 0
                elif(NUMBER < 0):
                    NUMBER = 99

                if(NUMBER == 0):
                    zeros += 1

    print(zeros)