# PROGRAM TO FIND THE LONGEST CONSECUTIVE SEQUENCE LENGTH USING BRUTE FORCE

class Solution:
    def maxLen(self,nums:list):
        
        n = len(nums)
        
        longest = 1
        
        for i in range(n):
            ele = nums[i]
            count = 0
            
            while ele in nums:
                count+=1
                ele+=1
            
            longest = max(count,longest)
        
        return longest

def main():
    
    sol = Solution()
    
    n = int(input("\nEnter no. of elements : "))
    print("Enter element : ")
    li = [int(input()) for _ in range(n)]
    
    print(f"\nLongest sequence : {sol.maxLen(li)}")

if __name__=="__main__":
    main()