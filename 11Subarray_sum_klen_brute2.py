# PROGRAM TO FIND THE LENGTH OF LONGEST SUB_ARRAY WITH GIVEN SUM K WITH QUITE BETTER BRUTE FORCE 

class Solution:
    def lenMax(self,li:list,k:int)->int:
        
        n = len(li)
        
        longest = 0
        
        for i in range(n):
            sum = 0
            for j in range(i,n):
                sum+=li[j]
                if sum==k:
                    longest = max(longest,j-i+1)
        
        return longest
    
def main():
    
    n = int(input("Enter no. of elements : "))
    print("Enter elements : ")
    li = [int(input()) for _ in range(n)]
    
    sol = Solution()
    
    k = int(input("\nEnter target k sum : "))
    
    print(f"\nLongest subarray length with {k} sum is : {sol.lenMax(li,k)}")

if __name__=="__main__":
    main()