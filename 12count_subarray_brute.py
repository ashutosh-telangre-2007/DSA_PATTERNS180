# PROGRAM TO FIND COUNT OF SUBARRAYS HAVING THE SUM EQUAL TO K

class Solution:
    def countSub(self,li:list,k:int)->int:
        
        n = len(li)
        
        count = 0
        
        for i in range(n):
            sum = 0
            for j in range(i,n):
                sum+=li[j]
                
                if sum==k:
                    count+=1
        
        return count

def main():
    
    n = int(input("Enter no. of elements : "))
    print("Enter elements : ")
    li = [int(input()) for _ in range(n)]

    sol = Solution()
    
    k = int(input("Enter sum : "))

    print(f"\nNo. of Subarray with given sum {k} : {sol.countSub(li,k)}")
    
    
if __name__=="__main__":
    main()