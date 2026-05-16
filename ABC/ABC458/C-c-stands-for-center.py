# Problem: ABC458 C - C stands for center
# Difficulty: 300 points
# Link: https://atcoder.jp/contests/abc458/tasks/abc458_c
# Time Complexity: O(n) where n is length of string
# Space Complexity: O(1) just use a variable
# Approach: We iterate through the string and when character 'C' is found we just check the minimum of the character on the left and right of it to determine
# the number of substring it can be the center of. We do this for 'C' in the string and keep building out count variable.


s = input()
substr_cnt = 0
for idx in range(len(s)):
  if s[idx] == 'C':
    substr_cnt+= (min(idx,len(s)-1-idx) + 1) #1 is for the self string with C only

print(substr_cnt)