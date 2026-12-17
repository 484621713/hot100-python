# 给定一个整数数组 nums 和一个整数目标值 target，
# 请你在该数组中找出 和为目标值 target  的那 两个 整数，并返回它们的数组下标。
# 你可以假设每种输入只会对应一个答案，
# 并且你不能使用两次相同的元素。
# 你可以按任意顺序返回答案。
#20261217，哈希
from typing import List 

class Solution:
    def two_sum(self,nums:List,target:int):
        biao={}
        for i,i_val in enumerate(nums):
            if target-i_val in biao:
                return [biao[target-i_val],i]
            biao[i_val]=i
        return
if __name__=="__main__":
    s=Solution()
    print(s.two_sum([1,2,3,4,5,6],11))

