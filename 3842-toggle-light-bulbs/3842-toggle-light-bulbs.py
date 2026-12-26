class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        n=len(bulbs)
        seen=set()
        for i in range(0,n):
            if bulbs[i] in seen:
                seen.remove(bulbs[i])
            else:
                seen.add(bulbs[i])

        if not seen:
            return []
        res=list(tuple(seen))
        return sorted(res)
    


        