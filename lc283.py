class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        non_zero = []
        zeros = []

        for num in nums:
            if num != 0:
                non_zero.append(num)
            else:
                zeros.append(num)

        result = non_zero + zeros

        for i in range(len(nums)):
            nums[i] = result[i]
