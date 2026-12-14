class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        
        for i in range(len(nums)):
            nums[i] = -1 * abs(nums[i])

        heapq.heapify(nums)

        res = abs(heapq.heappop(nums) * heapq.heappop(nums) * (10**5))

        return res



        
