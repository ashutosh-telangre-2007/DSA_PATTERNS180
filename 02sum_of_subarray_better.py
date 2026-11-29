# PROGRAM TO FIND MAX SUB ARRAY SUM USING O(n2) 

class Solution:
    def max_subarray_sum(self,li:list):
        
        n = len(li)
        
        max_sum = 0
        for i in range(n):
            sum = 0 
            for j in range(i,n):
                sum += li[j]
            max_sum = max(sum,max_sum)
        
        return max_sum


def main():
    
    n = int(input("Enter no. of element : "))
    print("Enter elements :")
    li = [int(input()) for _ in range(n)]
    
    sol = Solution()
    
    print(f"\nMAX SUBARRAY SUM : {sol.max_subarray_sum(li)}")

if __name__=="__main__":
    main()
            