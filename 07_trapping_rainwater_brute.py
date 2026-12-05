# PROGRAM TO CALCULATE THE TOTAL TRAPPED RAINWATER 

class Solution:
    def trappedWater(self,heights:list):
        
        n = len(heights)
        # Calculating the left max and right max values
        
        left_max = []  # WILL CONTAIN ALL LEFT HEIGHTED block
        right_max = [0]*n # WILL CONTAIN ALL RIGHT HEIGHTED block
        
        left_max.append(heights[0])
        for i in range(1,n):
            left_max.append(max(heights[i],left_max[i-1]))
        
        right_max[n-1] = heights[n-1]
        for i in range(n-2,-1,-1):
            right_max[i] = max(heights[i],right_max[i+1])
        
        
        # calculating total trapped water
        total_water = 0
        
        for i in range(n):
            left_block = left_max[i]
            right_block = right_max[i]
            
            if heights[i] < left_block and heights[i] < right_block:
                total_water+= min(left_block,right_block) - heights[i]
        
        return total_water

def main():
    
    heights = [3,0,2,0,4]
    
    sol = Solution()
    
    print(f"\nTOTAL TRAPPED WATER : {sol.trappedWater(heights)}")

if __name__=="__main__":
    main()