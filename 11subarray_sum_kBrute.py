# PROGRAM TO FIND THE LENGTH OF LONGEST SUB_ARRAY WITH WITH GIVEN SOME K USING BRUTE FORCE 

class Solution:
    def lenMax(self,li:list,k):
        
        n = len(li)
        
        longest = 0
        
        for i in range(n):
            for j in range(i,n):
                sum = 0
                for l in range(i,j):
                    sum+=li[l]
                if sum==k:
                    longest = max(longest,j-i)
        
        return longest
    
def main():
    
    n = int(input("Enter no. of element : "))
    print("Enter no. of elements : ")
    li = [int(input()) for _ in range(n)]
    
    sol = Solution()
    
    k = int(input("\nEnter sum for subarray : "))

    print(f"\nLength : {sol.lenMax(li,k)}")

if __name__=="__main__":
    main()