# PRINT PROGRAM MAXIMUM SUB ARRAY SUM USING BRUTE FORCE

class Solution:
    def max_subarray_sum(self,li:list):
        
        n = len(li)
        
        max_sum = float('-inf')
        for i in range(n):
            for j in range(i,n):
                sum = 0
                for k in range(i,j+1):
                    sum+=li[k]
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