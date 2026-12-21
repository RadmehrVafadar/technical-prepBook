# Start with an empty calendar. Accept a booking only if it avoids double booking.
# Return True if added or False if rejected.
#
# book(10, 20) -> True
# book(15, 25) -> False
# book(20, 30) -> True


"""
questions:
input: int, int
output: boolean


will start < end? yes
range of Calls? 1,000 Max

range of start? 0-10^9
range of end? 1-10^9
duplicates? yes
target complexity? no

"""

"""
time: O(n)
space: O(n)
"""

class Solution:
  def __init__(self):
    self.calander = []
  """
  # book(10, 20) -> True    C
  # book(15, 25) -> False   C
  # book(20, 30) -> True    C
  
  calander = [(10,20), (20, 30)]
  booking_start = 10
  booking_end = 20
  
  start = 20
  end = 30
  """
  def book(self, start, end):
    
    for booking_start, booking_end in self.calander:
      if not (end <= booking_start or booking_end <= start):
        return False
    
    self.calander.append((start, end))
    return True



