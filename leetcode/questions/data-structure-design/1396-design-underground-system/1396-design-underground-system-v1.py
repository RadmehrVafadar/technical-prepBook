# Record passenger check-ins and check-outs at train stations.
# Return the average travel time for completed trips from one station to another.
#
# checkIn(10, "A", 3)
# checkOut(10, "B", 8)
# getAverageTime("A", "B") -> 5.0
# checkIn(5, "A", 10)
# checkOut(5, "B", 16)
# getAverageTime("A", "B") -> 5.5

"""
questions:
input: checkin(int, str, int), getavg(str, str)
output: getaverage -> float, no return for checkin & checkout

range of id? 1-10^6 (inclusive)
range of len(stationName)? 1-10 (inclusive)
range of time? 1-10^6 (inclusive)

can a passanger have multiple active trips? no
range of Calls? 20,000 max
target complexity? no

is one used more then the other? no

direction matters and is counted sepiratly
it will only ask an averageTime if that trip has already been made
can trips overlap? yes
"""

class Solution:
  def __init__(self):
    self.activeTrips = {}
    self.doneTrips = {}
  """
  # checkIn(10, "A", 3)
  # checkOut(10, "B", 8)
  # getAverageTime("A", "B") -> 5.0
  
  activeTrips = {}
  start = "A"
  start_time = 3
  
  timeTake = 8 -3 = 5
  doneTrips = {A:{B:[5,1]}}
  """
  def checkIn(self, id, station, time):
    self.activeTrips[id] = (station, time)
  
  def checkOut(self, id, end, time):
    start, start_time = self.activeTrips[id]
    
    timeTakes = time - start_time
    
    if start not in self.doneTrips:
      self.doneTrips[start] = {}
    
    if end not in self.doneTrips[start]:
      self.doneTrips[start][end] = [0, 0] # sum of time it takes, number of times
    
    self.doneTrips[start][end][0] += timeTakes
    self.doneTrips[start][end][1] += 1
    
    del self.activeTrips[id]
      
          
  def getAverageTime(self, start, end):
    total, count = self.doneTrips[start][end]
    return float(total / count)


