# PROGRAM TO FIND MINIMUM IN ROTATED SORTED ARRAY 

class Solution:
    def minEle(self,li:list):
        
        n = len(li)
        
        low = 0
        high = n-1
        ans = float('inf')
        
        while low<=high:
            
            mid = (low+high)//2
            
            if li[low]<=li[mid]:
                ans = min(ans,li[low])
                low = mid+1
            else:
                ans = min(ans,li[mid])
                high = mid-1
        
        return ans
    
def main():
    
    sol = Solution()
    
    li =  [5,6,7,8,1,2,3,4]
    
    print(f"\nANSWER : {sol.minEle(li)}")

if __name__=="__main__":
    main()
                