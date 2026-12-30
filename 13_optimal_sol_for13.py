# PROGRAM TO COUNT THE SUBARRAYS HAVING XOS as k

class Solution:
    def countOFsub(self,li:list,k:int)->int:
        
        n = len(li)
        
        map = {0:1}
        count = 0
        xor = 0
        
        for i in range(n):
            
            xor = xor^li[i]
            
            rem = xor^k
            
            count+=map.get(rem,0)          # count+=rem
            map[xor] = map.get(xor,0)+1    # map[xor] += xor
        
        return  count

def main():
    
    # n = int(input("Enter no. of elements : "))
    # print("Enter no. of elements : ")
    # li = [int(input()) for _ in range(n)]
    
    # k = int(input("Enter sum : ")) 
    
    li = [4, 2, 2, 6, 4] 
    k = 6

    sol = Solution()
    
    print(f"\nCount subarrays : {sol.countOFsub(li,k)}") # ans must be 4
    
if __name__=="__main__":
    main()
        