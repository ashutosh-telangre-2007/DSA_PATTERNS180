# PROGRAM TO FIND COUNT OF SUBARRAY WITH GIVEN SUM K USING PREFIX SUM 

class Solution:
    def countSub(self,li:list,k:int)->int:
        
        n = len(li)
        
        preSum = {0:1}
        count = 0
        sum = 0
        
        for i in range(n):
            
            sum+=li[i]
            
            rem = sum-k
            
            count+=preSum.get(rem,0)            # count+=presum[rem]
            preSum[sum] = preSum.get(sum,0)+1   # presum[sum]+=1  
            
        return count
                
def main():
    
    n = int(input("Enter no. of elements : ")) 
    print("Enter elements : ")
    li = [int(input()) for _ in range(n)]
    
    sol = Solution()
    
    k = int(input("Enter sum : "))

    print(f"\nCount of Subarrays with sum {k} : {sol.countSub(li,k)}")

if __name__=="__main__":
    main()
    