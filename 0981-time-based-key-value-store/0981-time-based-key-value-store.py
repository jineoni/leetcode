class TimeMap:

    def __init__(self):
        self.d = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.d:
            self.d[key] = []
        self.d[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.d:
            return ""
        arr = self.d[key]
        left, right = 0, len(arr)-1
        while left <= right:
            mid = (left+right)//2
            if timestamp == arr[mid][0]:
                return arr[mid][1]
            elif timestamp > arr[mid][0]:
                left = mid + 1
            else:
                right = mid - 1
        if right >= 0:
            return arr[right][1]
        return ""
        


# Your TimeMap object will be instantiated and called as such:
# obj = TimeMap()
# obj.set(key,value,timestamp)
# param_2 = obj.get(key,timestamp)