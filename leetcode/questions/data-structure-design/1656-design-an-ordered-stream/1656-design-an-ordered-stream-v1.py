# Design a class initialized with n. Pairs of IDs and strings arrive out of order.
# Each insert must return the longest available run of values in ID order
# starting at the first ID still owed, initially 1.
#
# n = 3
# insert(3, "peach") -> []
# insert(1, "plums") -> ["plums"]
# insert(2, "apple") -> ["apple", "peach"]


"""
questions:
inputs: int: n, int:id, str:word 
output: list (strings)

range of n? 1-1,000 (inclusive)
range of word? 5
duplicate ID's? no
target complexity? no
ordrered? no

range of calls? n insert calls 
"""


"""
time: O(n)
space: O(n)
"""

class Solution:
  def __init__(self, n):
    self.n = n
    self.pairs = [None for _ in range(n)]
    self.index = 0
  """
  # n = 3
  # insert(3, "peach") -> []     C
  # insert(1, "plums") -> ["plums"] C
  # insert(2, "apple") -> ["apple", "peach"] C
  
  pairs = ["plums", "apple", "peach"]
  index = 3
  
  result = ["apple", "peach"]
  """
  def insert(self, id, word):
    self.pairs[id-1] = word
    result = []

    while self.index < self.n and self.pairs[self.index] != None:
      result.append(self.pairs[self.index])
      self.index += 1
    
    return result
    

