import math

class day6():
    def calculate(self, path):
        with open(path, "r") as f:
            file = f.readlines()

            matix = [

            ]
            for i, ii in enumerate(file):
                matix.append([x for x in ii])

        operators = [i for i, x in enumerate(matix[-1]) if x == "+" or x == "*"]
        all_operators = []

        for i in operators:
            all_operators.append(matix[-1][i])
        
        # print(operators)

        all_numbers = []
        for i in matix[:-1]:
            solve = i[:-1]
            # print(solve)

            Numbers = []

            for x, o in enumerate(operators):
                operatorSymbol = matix[-1][o]
                NextOperator = operators[x+1] if x + 1 < len(operators) else None
                # print(NextOperator)
                Number = solve[o:NextOperator]
                if Number[-1] == ' ' and NextOperator != None:
                    Number = Number[:-1]

                # print(Number)
                Numbers.append(Number)
                # Numbers.append(operatorSymbol)
                # print(Number)

            all_numbers.append(Numbers)

        calcs = {}
        for y in range(len(operators)):
            calcs[y] = []
            for i, x in enumerate(all_numbers):
                # print(y, x[y])
                calcs[y].append(x[y])


        results = []
        for i in calcs:
            operation = []
            for x in range(len(list(max(calcs[i])))):
                # print(x, calcs[i][x])
                rows = calcs[i]
                operation.append([rows[row][x] for row in range(len(rows))])
            
            results.append(list(reversed([int(''.join(ch for ch in row if ch.strip())) for row in operation])))
        
        ####################################################################################
        ####################################################################################
        ####################################################################################
        all_operators = list(reversed(all_operators))
        results = list(reversed(results))
        calc_results = []

        for i, x in enumerate(all_operators):
            calcul = results[i]
            if x == "*":
                calc_results.append(math.prod(calcul))
            elif x == "+":
                calc_results.append(sum(calcul))

        return calc_results
    
if __name__ == "__main__":
    day = day6()

    values = day.calculate("./day.6.txt")

    print(sum(values))