# Implement a calendar that starts empty. book(start, end) adds an event
# and returns True if it fits. Otherwise, reject it and return False.
# Events cannot overlap.
#
# book(4, 9) -> True
# book(7, 12) -> False
# book(9, 14) -> True

"""
questions:
- more new bookings? no same 
- only overlap if one starts is less then another end
- is start < end
- what is range of book[start, end]? 0-10^9 
- target complexit? no

*- maximum number of booking requests? 0-1,000

input: int
output: boolean
"""


"""
time: O(n)
space: O(n)
"""

class Solution:
  def __init__(self):
    self.calander = []
    
  def book(self, start, end):
    calander = self.calander
    
    
    for s, e in calander:
      if not (e <= start or end <= s):
        return False
        
    calander.append((start, end))
    return True  
    
        
    
    
    
    



