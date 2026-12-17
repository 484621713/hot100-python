# 给你一个字符串数组，请你将 字母异位词 组合在一起。可以按任意顺序返回结果列表。
#20261217 用一个哈希去存放已经出现过的字母组合
from typing import List

class Solution:
    def yiwei(self,strs:List[str]):
        biao={}#字典类型
        for i in strs:#遍历
            i_new="".join(sorted(i))#sorted把i按unicode排序，join再拼接
            if i_new not in biao:
                biao[i_new]=[]
            biao[i_new].append(i)#字典类型
        return list(biao.values())#不转list则是dict_values

if __name__=="__main__":
    a=Solution()
    print(a.yiwei(["eat", "tea", "tan", "ate", "nat", "bat"]))

