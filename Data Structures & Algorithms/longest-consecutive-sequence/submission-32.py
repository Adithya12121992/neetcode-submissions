class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        cnt = 0
        nums_set = set(nums) # o(n)
        seen = set()
        if not nums:
            return 0
        for start_val in nums_set:
            if start_val in seen:
                continue
            interim_cnt = 0
            interim_start_val = start_val
            while interim_start_val in nums_set:
                seen.add(interim_start_val)
                interim_start_val+=1
                interim_cnt +=1
            cnt=max(cnt, interim_cnt)
        return cnt
