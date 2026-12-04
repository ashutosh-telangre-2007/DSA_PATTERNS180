# PROGRAM TO SOLVING THE THREESOME PROBLEM USING BETTER SOLUTION

class Solution:
    def threesum(self,nums:list):
        
        result_set = set()
        
        n = len(nums)
        
        for i in range(n):
            hashset = set()
            for j in range(i+1,n):
                third = -(nums[i]+nums[j])
                
                if third in hashset:
                    triplet = tuple(sorted((nums[i],nums[j],third)))
                    result_set.add(triplet)
                
                hashset.add(nums[j])
        
        return result_set

def main():
    
    li = [-1,0,1,2,-1,4]
        
    sol = Solution()
        
    print(sol.threesum(li))

if __name__=="__main__":
    main()
                