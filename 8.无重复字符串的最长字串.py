# 给定一个字符串 s ，请你找出其中不含有重复字符的 最长 子串 的长度。
#20231224
from collections import Counter

class Solution:
    def zuichang(self,s:str):
        max_v=0
        left=0
        biao=Counter()
        for i,i_val in enumerate(s):
            biao[i_val]+=1
            while biao[i_val]>1:
                biao[s[left]]-=1
                left+=1
            max_v=max(max_v,i-left+1)
        return max_v
if __name__=="__main__":
    s=Solution()
    print(s.zuichang("asgeggsav"))
