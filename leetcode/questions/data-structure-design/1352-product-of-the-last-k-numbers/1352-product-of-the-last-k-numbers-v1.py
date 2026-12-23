# Start with an empty stream of integers.
# add(num) appends num. getProduct(k) returns the product of the k most recent integers.
#
# add(2), add(5), add(4), getProduct(2) -> 20
# add(8), getProduct(2) -> 32

"""
questions:
input: add(int), getProduct(int) 
output: integer

range of num? 0-100 (inclusive)
range of k? 1-40,000 (inclusive)
k never exeeds added values

range of Calls? 40,000 max
no target complextiy
integer overflows? no
duplicates? yes


1 2 3 5 6 7
0 1 2 3 4 
6 - 2 = 4

time: O(n)
space: O(n)
"""
class Solution:
  def __init__(self):
    self.stk = []
  
  def add(self, num):
    self.stk.append(num)
  """
  # add(2), add(5), add(4), getProduct(2) -> 20
  # add(8), getProduct(2) -> 32
  
  stk = [2, 5, 4]
  index = 3 - 2 = 1
  val = 2
  result = 1 * 5 * 4 = 20
  =-- 20
  
  """
  
  def getProduct(self, k):
    n = len(self.stk)
    index = n - k
    result = 1
    for val in range(index, n):
      result *= self.stk[val] 
    
    return result


"""
followup:
constant time for both operations:
add(2), add(0), add(3) k=3 -> 5
[2, 1, 3] 5-2 = 3 -1 = 2
[]
time: O(1)
space: O(n)

"""

class Solution:
  def __init__(self):
    self.stk = [1]
  
  def add(self, num):
    if num == 0:
      self.stk = [1]
    else:
      self.stk.append(( num * self.stk[-1] ))
    
  def getProduct(self, k):
    n = len(self.stk)
    index = n - k
    
    if index <= 0:
      return 0
    
    return (self.stk[-1] // self.stk[index-1])
    
    
