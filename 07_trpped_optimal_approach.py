# PROGRAM TO FINDING THE TRAPPED RAINWATER WITHOUT MAINTAINING 

class Solution:
    def trapped_rainwater(self,heights:list):
        
        n = len(heights)
        
        total_water = 0
        
        for i in range(n):
            
            left_max = 0
            right_max = 0
            
            # calculating left_max
            for j in range(i+1):
                left_max = max(heights[j],left_max)
            
            # calculating right max
            for k in range(i,n):
                right_max = max(heights[k],right_max)
            
            # calculating total trapped rain water
            
            if heights[i] < left_max and heights[i] < right_max:
                total_water+= min(left_max,right_max) - heights[i]
        
        return total_water

def main():
    
    heights = [3,0,2,0,4]
    
    sol = Solution()
    
    print(f"\nTOTAL TRAPPED WATER : {sol.trapped_rainwater(heights)}")

if __name__=="__main__":
    main()
            
            
        