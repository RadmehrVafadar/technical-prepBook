# Given a nonnegative integer, return the largest integer you can get by
# swapping at most one pair of its decimal digits.
#
# 2736 -> 7236
# 9973 -> 9973
"""
Questions:
input: int
output: int

range of len(num)? 0-10^8 (inclusive)
target complexity? no
if already maximal, already as is. (at most one swap)
"""


"""
Approach:
Time: O( (n*(n-1))/2) 
Space: O(1)
"""

"""
Approach:
Time: O(n^2)
Space: O(n)
"""

class Solution:
  def swapTwo(num):
    num = str(num)
    numList = []
    for digit in num:
      numList.append(digit)
    """
    # 2736 -> 7236
    numList = [7, 2, 3, 6] #4
               l  r
    l = 0
    maxIndex = 2
    temp = 7
    1993
    9993
    """
    l = 0
    while l < len(numList):
      if numList[l] == "9":
        l += 1
        continue
      maxIndex = l
      for r in range(len(numList)-1, l, -1):
        if int(numList[r]) > int(numList[maxIndex]):
          maxIndex = r
      if maxIndex != l:
        temp = numList[maxIndex]
        numList[maxIndex] = numList[l]
        numList[l] = temp
        break
      l += 1
    
     res = int("".join(numList))
     return res
          
          
        
        
    

