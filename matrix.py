# matrix=[[1,2,3],[4,5,6],[7,8,9]]
# print(matrix)

# num of rows
# print(len(matrix))

# num of columns
# print(len(matrix[0]))

# specific value in matrix
# print(matrix[1][1])


# prints all rows and columns of matrix
# for i in range(len(matrix)):
#     for j in range (len(matrix[0])):
#         print(matrix[i][j], end=" ")
#     print("\n")


# matrix_a=[[1,2],[3,4]]

# matrix_b=[[5,6],[7,8]]

# matrix_sum=[[0,0],[0,0]]

# for i in range(2):
#     for j in range(2):
#         matrix_sum[i][j]=matrix_a[i][j]+matrix_b[i][j]
    
# for i in range(2):
#     for j in range(2):     
#         print(matrix_sum[i][j],end=" ")
#     print("\n")



matrix=[[9,2,3],[4,5,6],[7,8,9]]

matrix_b=[[1,2,3],[4,5,6],[7,8,9]]

matrix_sub=[[0,0,0],[0,0,0],[0,0,0]]

for i in range (3):
    for j in range(3):
        matrix_sub[i][j]=matrix[i][j]-matrix_b[i][j]

for i in range (3):
    for j in range(3):
        print(matrix_sub[i][j],end=" ")
    print("\n")



