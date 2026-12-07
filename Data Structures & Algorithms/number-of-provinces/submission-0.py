class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        n = len(isConnected)                    # 3 cities
        seen = set()
        provinces = 0
        for city in range(n):                   # 0, 1, 2
            if city in seen:                    # 1 is already in 0's group → skip
                continue
            provinces += 1                      # new group: 1, then 2
            stack = [city]                      # to-do list
            seen.add(city)                      # mark when added
            while stack:
                cur = stack.pop()               # 0, then 1
                for nb in range(n):             # check every other city
                    if isConnected[cur][nb] == 1 and nb not in seen:
                        seen.add(nb)            # 1 joins 0's province
                        stack.append(nb)
        return provinces                        # 2