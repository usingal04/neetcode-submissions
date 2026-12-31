class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        
        k = 1
        j = 0

        for i in range(1, len(nums)):
            if nums[i] != nums[j]:
                j += 1
                nums[j] = nums[i]
                k += 1
        
        return k