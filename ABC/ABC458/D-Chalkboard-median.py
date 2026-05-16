# Problem: ABC458 D - Chalkboard median
# Difficulty: 400 points
# Link: https://atcoder.jp/contests/abc320/tasks/abc458_d
# Time Complexity: O(n log n) as each insertion is log n and there are n elements
# Space Complexity: O(n) as all elements are stored in the heap.
# Approach: Since this problem involves 'dynamic order statistics' as the list growns with each input and we have to keep it 'dynamically sorted' and keep track of the median
# we use a heap with left side being a max heap and right side a min heap. the top element of max heap stores the median.


import heapq
x = int(input())
q= int(input())
#heap solution
left = [-x]
right = []
for _ in range(q):

    f, s = map(int, input().split())

    for val in (f, s):

        heapq.heappush(left, -val)

        heapq.heappush(right, -heapq.heappop(left))

        if len(right) > len(left):
            heapq.heappush(left, -heapq.heappop(right))

    print(-left[0])