# PROGRAM TO SOLVE THE TWO SUM PROBLEM USING BETTER SOLUTION 

class Solution:
    def twoSUM(self,nums:list,target:int):
        
        n = len(nums)
        
        map = {}
        
        for idx in range(n):
             
            ele = nums[idx]
            
            more = target-ele
            
            if more in map:
                return [idx,map[more]]
            
            if nums[idx] not in map:
                map[nums[idx]] = idx
        
        print(f"\nfor reference : {map}")
        return None

def main():
    
    n = int(input("Enter no. of elements : "))
    print("Enter elements : ")
    li = [int(input()) for _ in range(n)]
    
    sol = Solution()
    
    tar = int(input("Enter target : "))

    
    print(f"\nTWO SUM ANS : {sol.twoSUM(li,tar)}")

if __name__=="__main__":
    main()
            