# Problem: ABC458 B - Count Adjacent Cells
# Difficulty: 200 points
# Link: https://atcoder.jp/contests/abc458/tasks/abc458_b
# Time Complexity: O(rowsxcols) which is the size of the grid to be created
# Space Complexity: O(rowsxcols) as we generate a grid of this size
# Approach: We handle edge cases of rows and/or column being 1 separately. We can establish a pattern that the edges will have 3 adjacent cells,
# the inner parts will have 4 adjacent cells and corner will have 2 adjacent cells. We generate the dp grid accordingly.

row,col = map(int,input().split())
dp = [[0 for _ in range(col)] for _ in range(row)]

if row==1 and col==1:
  print(0)
  exit()


if row==1:
  dp[0][0]=1
  dp[0][col-1]=1
  for j in range(1,col-1):
    dp[0][j] = 2
  for r in dp:
    print(*r)
      

elif col==1:
  dp[0][0] = 1
  dp[row-1][0]=1
  for i in range(1,row-1):
    dp[i][0] = 2
  for r in dp:
    print(*r)
  
# else both are >1
elif row>1 and col>1:
  for i in range(1,row-1):
    for j in range(1,col-1):
      dp[i][j]=4
  for c in range(col):
    dp[0][c] = 3
    dp[row-1][c]=3
  for r in range(row):
    dp[r][0] = 3
    dp[r][col-1]=3
  #then set the edges
  dp[0][0] = 2
  dp[row-1][0]=2
  dp[0][col-1]=2
  dp[row-1][col-1] =2
  for r in dp:
    print(*r)