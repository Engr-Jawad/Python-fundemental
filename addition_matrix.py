# # Define two 3x3 matrices using lists
# matrix_a = [[1, 2, 3],
#              [4, 5, 6],
#              [7, 8, 9]]

# matrix_b = [[9, 8, 7],
#              [6, 5, 4],
#              [3, 2, 1]]

# # Initialize a result matrix with zeros
# result = [[0 for _ in range(3)] for _ in range(3)]

# # Add the two matrices
# for i in range(3):
#     for j in range(3):
#         result[i][j] = matrix_a[i][j] + matrix_b[i][j]

# print("Result of matrix addition:")
# for row in result:
#     print(row)
# #
matrix_a=[
[1,2,3],
[4,5,6],
[7,8,9]]

matrix_b=[[9,8,7],
[6,5,4],
[3,2,1]]

result=[[0 for _ in range(3)] for _ in range(3)]

for i in range(3):
    for j in range(3):
        result[i][j]=matrix_a[i][j]+matrix_b[i][j]
print ("addition of matrix is equall to ::::")
for row in result:
    print(row)