class TimeMap:

    def __init__(self):
        self.hashmap = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        values = self.hashmap.get(key, [])
        values.append((timestamp, value))
        self.hashmap[key] = values

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.hashmap:
            return ""
        valueList = self.hashmap[key]

        if timestamp < valueList[0][0]:
            return ""

        left = 0
        right = len(valueList)-1
        while left < right:
            middle = (left + right) // 2 + 1
            curTimeStamp, curValue = valueList[middle]
            if curTimeStamp == timestamp:
                return curValue
            if curTimeStamp < timestamp:
                left = middle
            else:
                right = middle - 1
        
        return valueList[left][1]