class Solution:
    def trap(self, height: List[int]) -> int:
        lmax,rmax = height[0],height[len(height)-1]
        l,r = 0,len(height)-1
        water = 0

        while l < r:

            if height[l] <= height[r]:
                lmax = max(lmax,height[l])
                water += lmax - height[l]
                l += 1
            else:
                rmax = max(rmax,height[r])
                water += rmax - height[r]
                r -= 1

        return water