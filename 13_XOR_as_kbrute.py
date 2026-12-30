# PROGRAM TO COUNT SUBARRAYS WITH GIVE xor AS K USING BRUTE FORCE

class Solution:
    def countOFsub(self,li:list,k:int)->int:
        
        n = len(li)
        count = 0
        
        for i in range(n):
            xor = 0
            for j in range(i,n):
                xor ^= li[j]
                
                if xor==k:
                    count+=1
        
        return count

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