class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = sum(nums)
        if total % 2 == 1:
            return False
        
        target = total // 2
        dp = set()
        dp.add(0)

        for i in range(len(nums) - 1, -1, -1):
            nextdp = set()
            
            for t in dp:
                if t == target:
                    return True

                nextdp.add(t)
                nextdp.add(t + nums[i])
            
            dp = nextdp
        
        return True if target in dp else False