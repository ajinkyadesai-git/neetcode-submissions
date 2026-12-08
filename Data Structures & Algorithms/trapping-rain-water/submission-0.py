class Solution:
    def trap(self, height):
        n = len(height)
        if n == 0:
            return 0
        max_left = [0] * n
        max_right = [0] * n
        max_left[0] = height[0]
        for i in range(1, n):                        # 4 4 4 4 4 5
            max_left[i] = max(max_left[i - 1], height[i])
        max_right[n - 1] = height[n - 1]
        for i in range(n - 2, -1, -1):               # 5 5 5 5 5 5
            max_right[i] = max(max_right[i + 1], height[i])
        water = 0
        for i in range(n):
            water += min(max_left[i], max_right[i]) - height[i]   # 0+2+4+1+2+0
        return water                                 # 9