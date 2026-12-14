class Solution:
    def maxProduct(self, nums: List[int]) -> int:

        # Solution 1 - Using heapq
        # Time - O(n)  + (2 * log(n)) = O(n) ; the heapify will take O(n) and each push and pop takes O(logn)
        # Space - O(1) - modifying the array in place
        
        # for i in range(len(nums)):
        #     nums[i] = -1 * abs(nums[i])

        # heapq.heapify(nums)

        # return heapq.heappop(nums) * heapq.heappop(nums) * (10**5)


        # Solution 2 - Using only two variables is enough
        # Time - O(n)
        # Space - O(2) = O(1)

        
        highest = 0
        second_high = 0

        for n in nums:
            num = abs(n)
            if num >= highest:
                second_high = highest
                highest = num
            elif num > second_high:
                second_high = num
        return highest * second_high * (10**5)
