class Solution(object):
    def secondHighest(self, s):
        """
        :type s: str
        :rtype: int
        """
        seen=set()
        arr=[]
        for ch in s:
            if '0'<=ch<='9':
                if ch not in seen:
                    arr.append(int(ch))
                    seen.add(ch)
                
            
        arr.sort()
        if len(arr)<=1:
            return -1
        else:
            return arr[-2]

        