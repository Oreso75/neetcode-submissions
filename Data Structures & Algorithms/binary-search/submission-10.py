class Solution:
    def search(self, nums: List[int], target: int) -> int:
        if target not in nums: 
            return -1
        if len(nums) <= 2: 
            if target != nums[0]: 
                return 1
            else: 
                return 0 
        l = 0
        r = len(nums)-1
        if nums[l] == target or nums[r] == target: 
            return l if nums[l] == target else r  
        while nums[l] != target and nums[r] != target and l != r: 
            m = (l+r)//2
            if m == target: 
                return m 
            elif m < target: 
                l = m
            else: 
                r = m
        return m 
