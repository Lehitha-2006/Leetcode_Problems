class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        result = []
        def generate(current,index):
            if index == len(nums):
                result.append(current.copy())
                return
            current.append(nums[index])
            generate(current,index+1)#PickBranch
            current.pop()#Undo-backtrack
            generate(current,index+1)#Not Pick Branch
        generate([],0)
        return result