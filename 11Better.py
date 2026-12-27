# PROGRAM TO FIND THE LENGTH OF LONGEST SUB_ARRAY WITH GIVEN SUM 
class Solution:
    def lenMax(self,li:list,k:int)->int:
        
        n = len(li)
        longest = 0
        preMap = {}
        sum = 0
        
        for i in range(n):
            
            sum+=li[i]
            
            if sum==k:
                longest = max(longest,i+1)
            
            rem = sum-k
            
            if rem in preMap:
                length = i-preMap[rem]
                longest = max(length,longest)
            
            if sum not in preMap:
                preMap[sum] = i
            
        
        return longest
    
def main():
    
    n = int(input("Enter no. of elements : "))
    print("Enter elements : ")
    li = [int(input()) for _ in range(n)]
    
    k = int(input("Enter sum k : "))
    
    sol = Solution()
    
    print(f"\nLength of max sub_array with given length : {sol.lenMax(li,k)}")

if __name__=="__main__":
    main()