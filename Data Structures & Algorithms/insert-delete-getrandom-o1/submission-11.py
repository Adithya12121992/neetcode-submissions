class RandomizedSet:

    def __init__(self):
        self.numset = {}
        self.nums = []

    def insert(self, val: int) -> bool:
        if val in self.numset:
            return False
        self.numset[val] = len(self.nums)
        self.nums.append(val)
        return True

    def remove(self, val: int) -> bool:
        if val not in self.numset:
            return False
        num, idx = val, self.numset[val]
        self.nums[-1], self.nums[idx] = self.nums[idx], self.nums[-1]
        self.numset[self.nums[idx]] = idx
        self.nums.pop()
        del self.numset[val]
        return True

    def getRandom(self) -> int:
        return self.nums[random.randint(0, len(self.nums)-1)]


# Your RandomizedSet object will be instantiated and called as such:
# obj = RandomizedSet()
# param_1 = obj.insert(val)
# param_2 = obj.remove(val)
# param_3 = obj.getRandom()