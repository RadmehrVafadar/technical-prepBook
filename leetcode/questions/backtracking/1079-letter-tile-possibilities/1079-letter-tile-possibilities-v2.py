# Each character in tiles represents one letter tile.
# Return how many distinct nonempty strings you can form using each tile at most once.
#
# "AAB" -> 8
# "V" -> 1


"""
questions:
input: string of uppercase english charaters?
output: int

range of len(string)? 1-7 (inclusive)
duplicates? yes
a-z? 26 letters
target complexity? no
"""

"""
time: O(2^n)
space: O(m)
"""



"""
    "AAB" -> 8
    
    {"A": 1, "B": 1}
    sum = 1 + backtracking()
        
        Backtracking()#2
          A:0
          sum = 1 + backtracking()
          
          backtracking()#3
            sum += 1
    
    backtracking(0)
      char = A
      sum = 1
    """
"""
time: 
space: O(n)
"""
from collections import Counter

class Solution:
  def tileLetters(self, string):
    count = Counter(string)
    """
  
    backtracking():
      {A:1, B:1}
      sum = 1 + 1
      
      
      - #1_backtracking()
        {A:0, B:1}
        sum = 1 + 0 = 1
          
          - #2_backtracking() -> 0
            {A:0, B:0}
            sum = 0
        
    """
    def backtracking():
      sum = 0
      for char in count:
        if count[char] < 1:
          continue
        
        count[char] -= 1
        sum += 1
        sum += backtracking()
        count[char] += 1
        
      return sum
        
    
    return backtracking()
      
      
      
      





