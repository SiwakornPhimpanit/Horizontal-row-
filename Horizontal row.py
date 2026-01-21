row = int(input("Enter number of rows: "))

for i in range(row):
    for j in range(row * 2 - 1):
        if j >= (row - 1 - i) and j <= (row - 1 + i):
            print("#", end=" ")
        else:
            print("o", end=" ")
    print()
