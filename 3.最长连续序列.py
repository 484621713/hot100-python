# 给定一个未排序的整数数组 nums ，找出数字连续的最长序列（不要求序列元素在原数组中连续）的长度。
#20261217
from typing import List

class Solution:
    def zuichang(self,nums:List[int]):
        ans=0
        new_nums=set(nums)#1.去重，2.集合查询简单
        for i,i_val in enumerate(new_nums):#用不到i，所以优化是for i in new_nums:
            if i_val-1 not in new_nums:#每次找到底层一个元素
                cur_long=1#不知道是不是最优，所以设置个当前长度和当前值，之后比较赋值
                cur_i=i_val
                while cur_i+1 in new_nums:
                    cur_i+=1
                    cur_long+=1
                #找完完全的长度后比较赋值
                ans=max(ans,cur_long)
        return ans
if __name__=="__main__":
    a=Solution()
    print(a.zuichang([100,4,200,1,3,2,5]))