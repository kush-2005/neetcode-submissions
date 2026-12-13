class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix=[1]* len(nums)
        suffix=[1]* len(nums)
        output =[]

        # Prefix product
        product = 1
        for i in range(len(nums)):
            prefix[i] = product
            product *= nums[i]
        # Suffix product
        product = 1
        for i in range(len(nums)-1,-1,-1):
            suffix[i] = product
            product *= nums[i]

        for i in range(len(nums)):
            output.append(prefix[i] * suffix[i])
        return output
