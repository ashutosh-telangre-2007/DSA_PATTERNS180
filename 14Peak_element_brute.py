# PROGRAM TO FIND PEAK ELEMENT USING LINEAR SEARCH 

class Solution:
    def findPeak(self,li:list):
        
        n = len(li)
        
        for i in range(n):
            if (i==0 or li[i-1] < li[i]) and (i==n-1 or li[i]>li[i+1]):
                return li[i]

def main():
    
    n = int(input("Enter elements : "))
    print("Enter elements : ")
    li = [int(input()) for _ in range(n)]
    
    sol = Solution()
    
    print(f"\nPeak Element : {sol.findPeak(li)}")
    
    
if __name__=="__main__":
    main()