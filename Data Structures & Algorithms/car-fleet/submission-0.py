class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = list(zip(position, speed))
        # sort by position, asc
        cars.sort(key=lambda car: car[0])
        n = len(cars)

        prevTime = (target - cars[n-1][0]) / cars[n-1][1]
        numFleet = 1
        
        for i in range(n-1, -1, -1):
            curPos, curSpeed = cars[i]
            curTime = (target - curPos) / curSpeed
            if curTime > prevTime:
                numFleet += 1
                prevTime = curTime

        return numFleet
                