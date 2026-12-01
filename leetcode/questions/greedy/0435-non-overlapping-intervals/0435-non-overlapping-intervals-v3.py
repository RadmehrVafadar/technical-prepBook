# Given a list of [start, end] intervals, return the minimum number
# you must remove so the remaining intervals do not overlap.
#
# [[1, 2], [2, 3], [3, 4], [1, 3]] -> 1
# [[1, 2], [1, 2], [1, 2]] -> 2

"""
Questions:
input: list of list of ints
output: int

range of len(inter)? 1-100,000 (inclusive)
range of inter[i]? -50,000/50,000 (inclusive)

start < end so never the same.
sorted? no
modify? yes
duplicates? yes

what if interval have no overlaps? zero
are the overlaps inclusive or not? only overlap if end > the next ones start

target complexity? no
"""

"""
Approach:
Time: O(nlogn)
Space: O(n)
"""

class Solution:
  def nonOverlappingInt(self, intervals):
    stk = []
    intervals.sort()
    """
    intervals = [[1, 3], [2, 3], [3, 5]] -> 1
    stk = [[2,3], [3,5]]
    inter =
     
    """
    for inter in intervals:
      if not stk:
        stk.append(inter)
        continue
      
      if stk[-1][1] > inter[0]:
        if stk[-1][1] >= inter[1]:
          stk.pop()
          stk.append(inter)        
        
      else:
        stk.append(inter)
    return (len(intervals)-len(stk))
    



