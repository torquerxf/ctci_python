# Write an algorithm such that if an element in an MxN matrix is 0, its entire row and column are set to 0
def zero(matrix):
    # App. - maintain a record that a particular row or column is to be made zero
    # TC - O(mn) SC - O(n)
    if len(matrix) == 0:
        print('Empty matrix')
        return
    row = [0] * len(matrix)
    col = [0] * len(matrix[0])
    for i in range(len(matrix)):
        for j in range(len(matrix[0])):
            if matrix[i][j] == 0:
                row[i] = 1
                col[j] = 1
    for i in range(len(row)):
        if row[i] == 1:
            for j in range(len(col)):
                matrix[i][j] = 0
    
    for j in range(len(col)):
        if col[j] == 1:
            for i in range(len(row)):
                matrix[i][j] = 0
    print(matrix)

cases = [
    [[0]],
    [[1, 2],
     [3, 4]],
    [[1, 0],
     [3, 4]],
    [[1, 2, 3],
     [4, 0, 6],
     [7, 8, 9]],
    [[5, 6, 0, 8],
     [9, 10, 11, 12],
     [13, 0, 15, 16],
     [17, 18, 19, 20]],
    [],
    [[0, 0],
     [0, 0]],
    [[0, 2, 3],
    [4, 5, 6],
    [7, 8, 0]]
]

for m in cases:
    zero(m)