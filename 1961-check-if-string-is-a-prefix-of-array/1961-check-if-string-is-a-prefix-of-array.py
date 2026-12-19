class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
       
        i=0
        for word in words:
            j=0
            while j<len(word):
                if i==len(s):
                    return False

                if s[i]!=word[j]:
                    return False
                i+=1
                j+=1
            if i==len(s):
                return True
                
                

        return False
        