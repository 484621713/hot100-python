# 给定 n 个非负整数表示每个宽度为 1 的柱子的高度图，计算按此排列的柱子，下雨之后能接多少雨水。
#20261219
from typing import List

class Solution:
    def jieyushui(self,height:List[int]):
        n=len(height)
        pre_num=[0]*n
        pre_num[0]=height[0]
        for i in range(1,n):
            pre_num[i]=max(pre_num[i-1],height[i])
        hou_num=[0]*n
        hou_num[-1]=height[-1]
        for j in range(n-2,-1,-1):
            hou_num[j]=max(hou_num[j+1],height[j])
        ans=0
        for p,h,H in zip(pre_num,hou_num,height):
            ans+=(min(p,h)-H)
        return ans
if __name__=="__main__":
    s=Solution()
    print(s.jieyushui([0,1,0,2,1,0,1,3,2,1,2,1]))