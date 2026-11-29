# PROGRAM TO PRINT ALL POSSIBLE SUB-ARRAY

class Solution:
    def subarray_printing(self,li:list):
        
        n = len(li)
        for i in range(n):
            print("[",end="")
            for j in range(i,n):
                print(li[j],end=",")
            print("]")

def main():
    
    n = int(input("Enter no. of elements : "))
    print("Enter elements : ")
    li = [int(input()) for _ in range(n)]
    
    sol = Solution()
    
    sol.subarray_printing(li)

if __name__=="__main__":
    main()