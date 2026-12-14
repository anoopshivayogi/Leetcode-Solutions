class Solution:
    def maxProduct(self, nums: List[int]) -> int:

        # Solution 1 - Using heapq
        # Time - O(n)  + (2 * log(n)) = O(n) ; the heapify will take O(n) and each push and pop takes O(logn)
        # Space - O(n)
        
        for i in range(len(nums)):
            nums[i] = -1 * abs(nums[i])

        heapq.heapify(nums)

        res = abs(heapq.heappop(nums) * heapq.heappop(nums) * (10**5))

        return res



        
