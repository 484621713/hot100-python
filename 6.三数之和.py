# 给你一个整数数组nums ，判断是否存在三元组[nums[i], nums[j], nums[k]]
# 满足i != j、i != k且j != k ，同时还满足
# nums[i] + nums[j] + nums[k] == 0 。请你返回所有和为0
# 且不重复的三元组。注意：答案中不可以包含重复的三元组。
#20261219
from typing import List
class Solution:
    def sanshu(self,nums:List[int]):
        ans=[]
        nums.sort()#原地从小到大排序
        n=len(nums)
        for i in range(n-2):#右边需要留两个
            if nums[i]+nums[i+1]+nums[i+2]>0:#3次剪枝。最小三个数大于0，退出
                break
            if nums[i]+nums[-1]+nums[-2]<0:#加上最大两个小于0，continue
                continue
            if i>0 and nums[i]==nums[i-1]:#跳过相同数
                continue
            left=i+1
            right=n-1
            while left<right:
                summ=nums[left]+nums[right]+nums[i]
                if summ>0:
                    right-=1
                elif summ<0:
                    left+=1
                else:
                    ans.append([nums[i],nums[left],nums[right]])
                    left+=1
                    while left<right and nums[left]==nums[left-1]:#去除相同数
                        left+=1
                    right -= 1
                    while right>left and nums[right]==nums[right+1]:#去除相同数
                        right-=1
        return ans
if __name__=="__main__":
    a=Solution()
    print(a.sanshu([-1,0,1,2,-1,-4]))


