# Implement a counter whose ping(t) records a request at time t in milliseconds
# and returns the number of requests in the last 3000 milliseconds.
#
# Successive calls: ping(1), ping(100), ping(3001), ping(3002)
# Returns:          1,       2,         3,          3
"""
questions:
can a ping repeat? no (it will always increse)
does itself count in the ping? yes

input: int
output: int


range of calls? 10,000 
range of t? 1-1,000,000,000 (inclusive)
target complexity? no

time: O(n)
space: O(n)
"""


from collections import deque

class Solution:
  def __init__(self):
    self.queue = deque()
  """
  # Successive calls: ping(1), ping(100), ping(3001), ping(3002)
  # Returns:          1,        2,         3,          3
                      C         C          C           C
  
  queue = [100, 3001, 3002]
  
  """
  def ping(self, t):
    queue = self.queue
     
    queue.append(t)
    
    while queue[0] < (t - 3000):
      queue.popleft()
      
      
    return len(queue)











