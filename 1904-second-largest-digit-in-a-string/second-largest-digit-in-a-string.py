class Solution(object):
    def secondHighest(self, s):
        """
        :type s: str
        :rtype: int
        """
        sec=-1
        lar=-1
        for ch in s:
            if '0'<=ch<='9':
                digit=int(ch)
                if digit>lar:
                    sec=lar
                    lar=digit
                elif sec<digit<lar:
                    sec=digit
        return sec