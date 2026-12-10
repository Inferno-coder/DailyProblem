class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        mp={}
        for i,num in enumerate(nums):
            mp[num]=i
        for old,new in operations:
            ind=mp[old]
            nums[ind]=new
            mp[new]=ind
        return nums
