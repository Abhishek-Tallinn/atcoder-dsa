# Problem: ABC458 A - Chompers
# Difficulty: 200 points
# Link: https://atcoder.jp/contests/abc320/tasks/abc320_c
# Time Complexity: O(m) where m is the size of the sliced string
# Space Complexity: O(m) as new string is generated
# Approach: Very simple slicing of string remove n character from front and n from back

import sys

input = sys.stdin.readline

s = input().strip()
n = int(input())

print(s[n:len(s)-n])