class TimeMap:

    def __init__(self):
        self.dict1 = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.dict1:
            self.dict1[key] = {timestamp:value}
        else:
            self.dict1[key][timestamp] = value

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.dict1:
            return ""
        all_keys = list(self.dict1[key].keys())
        index = self._find_index(all_keys, timestamp)
        return self.dict1[key][index] if index is not None else ""
        # this contains all timestamps 
        # use Binary search to find that value or the closest value
    
    def _find_index(self, nums, target):
        diff = math.inf
        res = None
        left, right = 0, len(nums)-1
        while left<=right:
            pivot = (left+right)//2
            if nums[pivot] == target:
                return nums[pivot]
            elif nums[pivot] > target:
                right = pivot-1
            else:
                if (target-nums[pivot]) < diff:
                    diff = (target-nums[pivot])
                    res = nums[pivot]
                left = pivot+1
        return res
