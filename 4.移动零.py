# 给定一个数组nums，编写一个函数将所有 0
# 移动到数组的末尾，同时保持非零元素的相对顺序。
# 请注意 ，必须在不复制数组的情况下原地对数组进行操作。
#20261219 

from typing import List

class Solution:
    def yidongz(self,nums:List[int]):
        left=right=0#设置两个指针
        n=len(nums)
        while right<n:
            if nums[right] != 0:#右指针到不为0的地方，进行一次交换
                nums[right],nums[left]=nums[left],nums[right]
                left+=1#左指针移动
            right+=1#右指针要一直移
        return nums
if __name__=="__main__":
    a=Solution()
    print(a.yidongz([1,2,5,0,1,2,5,0]))
