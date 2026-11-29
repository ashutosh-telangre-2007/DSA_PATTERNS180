# PROGRAM TO FIND MAX SUB ARRAY SUM USING KADANE'S ALGORITHM

class Solution:
    def maxSUBARRAYsum(self,li:list):
        
        max_sum = float('-inf')
        sum = 0
        
        for num in li:
            
            sum+=num
            
            max_sum = max(sum,max_sum)
            
            if sum<0:
                sum=0
        
        return max_sum

def main():
    
    li = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
    
    sol = Solution()
    
    print(f"\nMAX SUB ARRAY SUM : {sol.maxSUBARRAYsum(li)}")
    
if __name__=="__main__":
    main()