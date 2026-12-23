# Add a new interval to a list of non-overlapping intervals sorted by start.
# Merge any overlaps and return the resulting list in start order.
#
# [[0, 0], [1, 3], [6, 9]], [2, 5] -> [[0, 0], [1, 5], [6, 9]]
# [[1, 2], [3, 5], [6, 7], [8, 10], [12, 16]], [4, 8] -> [[1, 2], [3, 10], [12, 16]]
"""
questions:

inptu: list of list of ints
ouput: list of list of ints

range of interval[a]? 0-100,000 (inclusive)
wellformed interval? yes
will start <= end? yes
are single point intervals allwoed? yes [3,3]
is sorted? yes
are they overlapping? no

range of len(invervals)? 0-10,000 (inclusive)
you will always get one interval
target complexity? no
modify input? yes



time: O(n)
space: O(n)
"""

class Solution:
  def addInterval(self, intervals, interval):
    stk = []
    
    if not intervals:
      return [interval]
    
    
    for inter in intervals:
      if inerval[0] < inter[0]:
        stka.append(inerval)

