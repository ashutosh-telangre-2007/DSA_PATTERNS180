# PROGRAM TO CALCULATE THE TRAPPED RAINWATER USING TWO POINTERS 

class Solution:
    def trapped_rainwater(self,heights:list):
        
        n = len(heights)
        left_max = 0
        right_max = 0
        total_water = 0
        
        l = 0
        r = n-1
        
        while l < r:
            if heights[l] <= heights[r]:
                if left_max > heights[l]:
                    total_water+= left_max-heights[l]
                else:
                    left_max = heights[l]
                l+=1
            else:
                if right_max > heights[r]:
                    total_water+= right_max-heights[r]
                else:
                    right_max = heights[r]
                r-=1
        
        return total_water

def main():
    
    heights = [3,0,2,0,4]
    
    sol = Solution()
    
    print(f"\nTOTAL TRAPPED WATER : {sol.trapped_rainwater(heights)}")

if __name__=="__main__":
    main()
            
            