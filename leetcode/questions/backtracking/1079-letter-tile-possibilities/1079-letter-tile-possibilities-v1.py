# Each character in tiles represents one letter tile.
# How many distinct nonempty strings can you form using each tile at most once?
#
# tiles = "AAB" -> 8
# tiles = "V" -> 1


"""
"AAB"
"A"
"AA"
"BAA"
"ABA"
"B"
"BA"
"AB"
"""

"""
questions:
intpput: string of uppercase english letters
output: int

range of len(tiles)? 1-7 (inclusive)
range of tiles[i]? all 26 uppercase a-z
modify string? no
will input be wellformed? yes
sorted? no
target complexity? no required
"""

"""
approach: 
time: O(2^n)
space: O(m)
"""

from collections import Counter
"""
input: "AAB"
output: 8

count = A:0, B:1
res = 5
backtracking = 2
c = B





"""
class Solution:
  def aplhaCol(tiles):
    count = Counter(tiles)
    
    def backtracking():
      res = 0
      for c in count:
        
        if count[c] > 0:
          count[c] -= 1
          res += 1
          res += backtracking()
          count[c] += 1
      return res
      
    return backtracking()
      
    




















