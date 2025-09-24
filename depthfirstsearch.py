import array as arr
n=int(input("enter the size: "))
print(n)
m=n
print("size of m is: ")
for i in range(n):
for j in range(m):
matrix=arr.random.arange(9)
print(matrix[i][j])
print( )
'''calculating the depthfirstsearch'''
for k in matrix:
for h in (matrix-1):
element=matrix[0][0]
if element<h:
element=h
print("the dfs size is: "len.h())
else:
print("cannot find the answer")

print( )