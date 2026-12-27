# PROGRAM TO SOLVE THE 11TH PROBLEM USING TWO POINTER

class Solution:
    def lenMax(self,li:list,k:int)->int:
        
        n = len(li)
        
        left = 0
        right = 0
        sum = li[0]
        longest = 0
        
        while right<n:
            while left<=right and sum>k:
                sum-=li[left]
                left+=1
            
            if sum==k:
                longest = max(longest,right-left+1)
            
            right+=1
            if right<n:
                sum+=li[right]
        
        return longest

def main():
    
    n = int(input("Enter no. of elements : "))
    print("Enter elements : ")
    li = [int(input()) for _ in range(n)]
    
    sol = Solution()
    
    k = int(input("Enter sum : "))
    
    print(f"\nLongest subarray sum with sum {k} : {sol.lenMax(li,k)}")

if __name__=="__main__":
    main()