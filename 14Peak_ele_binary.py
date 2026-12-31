# PROGRAM TO FINDING PEAK ELEMENTS USING BINARY SEARCH 

class Solution:
    def findPeak(self,li:list):
        
        n = len(li)
        
        if n==1:               # IF THERE IS ONLY ONE ELEMENT IN LIST
            return li[0]  
        
        if li[0] > li[1]:      # IF FIRST ELEMENT IS PEAK
            return li[0] 
        if li[n-1] > li[n-2] :   # IF THE LAST ELEMENT IS PEAK
            return li[n-1]
        
        low = 1
        high = n-2
        
        while low<high:
            
            mid = (low+high)//2
            
            if li[mid-1] < li[mid] > li[mid+1]:
                return li[mid]
            elif li[mid-1] < li[mid]:
                low = mid+1
            elif li[mid] > li[mid+1]:
                high = mid-1
            else:
                low = mid-1
        return -1 
    
def main():
    
    n = int(input("Enter no. of element : "))
    print("Enter elements : ")
    li = [int(input()) for _ in range(n)]
    
    sol = Solution()
    
    print(f"\nPeak Element : {sol.findPeak(li)}")
    
if __name__=="__main__":
    main()
     
                