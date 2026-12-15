from fractions import Fraction

ACTIONS = ["Tell", "Stay silent"]


# 1. Create the strategy matrix
def strategy_matrix(a, b, c, d):

    matrix = [
        [(a, a), (b, c)],
        [(c, b), (d, d)]
    ]

    return matrix


# 2. Find Nash equilibria in pure strategies
def pure_nash(matrix):

    equilibria = []

    for i in range(2):
        for j in range(2):

            a, b = matrix[i][j]

            # Neither group benefits from changing alone
            if (a <= matrix[1-i][j][0] and
                    b <= matrix[i][1-j][1]):

                equilibria.append((i, j))

    return equilibria


# 3. Find optimal pure strategies (saddle points)
def pure_strategies(gain):

    points = []

    for i in range(2):
        for j in range(2):

            row_min = min(gain[i])
            col_max = max(gain[0][j], gain[1][j])

            if row_min == gain[i][j] == col_max:
                points.append((i, j))

    if len(points) == 0:
        return False

    return points


# 4. Calculate optimal mixed strategies
def mixed_strategies(gain):

    if pure_strategies(gain):
        return False

    a = gain[0][0]
    b = gain[0][1]
    c = gain[1][0]
    d = gain[1][1]

    denominator = a - b - c + d

    p = Fraction(d - c, denominator)
    q = Fraction(d - b, denominator)

    strategy_A = (p, 1-p)
    strategy_B = (q, 1-q)

    return strategy_A, strategy_B


# 5. Calculate MinMax, MaxMin and security game value
def minmax_maxmin(gain):

    a = gain[0][0]
    b = gain[0][1]
    c = gain[1][0]
    d = gain[1][1]

    # Minimum of each row
    min_row1 = min(a, b)
    min_row2 = min(c, d)

    maxmin = max(min_row1, min_row2)

    # Maximum of each column
    max_col1 = max(a, c)
    max_col2 = max(b, d)

    minmax = min(max_col1, max_col2)

    # Calculate the value
    if maxmin == minmax:
        value = maxmin

    else:
        row, column = mixed_strategies(gain)

        value = row[0] * a + row[1] * c

    return minmax, maxmin, value


# 6. Read and verify integer inputs
def read_int(message, minimum=0):

    while True:
        try:
            number = int(input(message))

            if number >= minimum:
                return number

        except ValueError:
            pass

        print("Enter an integer of at least", minimum)


# 7. Main program
def main():

    n = read_int("Number of prisoners: ", 2)

    group_A = n // 2
    group_B = n - group_A

    print("Group A =", group_A)
    print("Group B =", group_B)

    print("\nEnter the prison sentences in years")

    a = read_int("Both groups tell: ")

    b = read_int("Only one tells, sentence of the teller: ")

    c = read_int("Sentence of the silent prisoner: ")

    d = read_int("Both groups stay silent: ")

    matrix = strategy_matrix(a, b, c, d)

    # Display the matrix
    print("\n--- STRATEGY MATRIX ---")

    print("A / B".ljust(16), "Tell".ljust(16), "Stay silent")

    for i in range(2):
        print(ACTIONS[i].ljust(16),
              str(matrix[i][0]).ljust(16),
              matrix[i][1])

    # Nash equilibria
    print("\n--- NASH EQUILIBRIA ---")

    equilibria = pure_nash(matrix)

    for i, j in equilibria:

        print("Group A:", ACTIONS[i])
        print("Group B:", ACTIONS[j])

        years_A, years_B = matrix[i][j]

        print("Years per person in A:", years_A)
        print("Years per person in B:", years_B)

    # Negative years represent gains
    gain = [
        [-a, -b],
        [-c, -d]
    ]

    print("\n--- GAIN MATRIX FOR A ---")

    for row in gain:
        print(row)

    # MinMax and MaxMin
    minmax, maxmin, value = minmax_maxmin(gain)

    print("\n--- WORST-CASE ANALYSIS ---")

    print("MinMax =", minmax)
    print("MaxMin =", maxmin)
    print("Security game value =", value)

    # Optimal strategies
    print("\n--- OPTIMAL STRATEGIES ---")

    result = pure_strategies(gain)

    if result != False:

        print("Pure strategies exist")

        for i, j in result:
            print("Group A:", ACTIONS[i])
            print("Worst-case Group B:", ACTIONS[j])

    else:

        print("Pure strategies: False")
        print("Calculating mixed strategies...")

        strategy_A, strategy_B = mixed_strategies(gain)

        print("\nGroup A security strategy")
        print("Tell:", strategy_A[0])
        print("Stay silent:", strategy_A[1])

        print("\nWorst-case Group B strategy")
        print("Tell:", strategy_B[0])
        print("Stay silent:", strategy_B[1])

        print("\nMixed Nash strategy for each group")
        print("Tell:", strategy_B[0])
        print("Stay silent:", strategy_B[1])

if __name__ == "__main__":
    main()

#   Number of prisoners: 5
#   Group A = 2
#   Group B = 3
#   
#   Enter the prison sentences in years
#   Both groups tell: 4
#   Only one tells, sentence of the teller: 0
#   Sentence of the silent prisoner: 1
#   Both groups stay silent: 2
#   
#   --- STRATEGY MATRIX ---
#   A / B            Tell             Stay silent
#   Tell             (4, 4)           (0, 1)
#   Stay silent      (1, 0)           (2, 2)
#   
#   --- NASH EQUILIBRIA ---
#   Group A: Tell
#   Group B: Stay silent
#   Years per person in A: 0
#   Years per person in B: 1
#   Total years of imprisonment: 3
#   Group A: Stay silent
#   Group B: Tell
#   Years per person in A: 1
#   Years per person in B: 0
#   Total years of imprisonment: 2
#   
#   --- GAIN MATRIX FOR A ---
#   [-4, 0]
#   [-1, -2]
#   
#   --- WORST-CASE ANALYSIS ---
#   MinMax = -1
#   MaxMin = -2
#   Security game value = -8/5
#   Guaranteed maximum expected years = 8/5
#   
#   --- OPTIMAL STRATEGIES ---
#   Pure strategies: False
#   Calculating mixed strategies...
#   
#   Group A security strategy
#   Tell: 1/5
#   Stay silent: 4/5
#   
#   Worst-case Group B strategy
#   Tell: 2/5
#   Stay silent: 3/5
#   
#   Mixed Nash strategy for each group
#   Tell: 2/5
#   Stay silent: 3/5