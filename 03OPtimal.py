# OPTIMAL SOLUTION FOR THE MAJORITY ELEMENT TWO

class Solution:
    def majority_ele(self,nums:list):
        
        ls = [] # for storing ans 
        
        n = len(nums)
        candidate1 = None
        count1 = 0
        
        candidate2 = None
        count2 = 0
        
        # same as booyer moore but we just using it for two candidates
        
        for num in nums:
            
            if count1==0 and num!=candidate2:
                candidate1 = num
                count1=1
            elif count2==0 and num!=candidate1:
                candidate2 = num
                count2=1
            elif num==candidate1:
                count1+=1
            elif num==candidate2:
                count2+=1
            else:
                count1-=1
                count2-=1
        
        if nums.count(candidate1)>(n//3):
            ls.append(candidate1)
        
        if nums.count(candidate2)>(n//3):
            ls.append(candidate2)
        
        return ls


def main():

    nums = [1, 1, 1, 1, 2, 2, 2]

   # Output: [1, 2]
    
    sol = Solution()
    
    print(f"\nMAJORITY ELEMENTS : {sol.majority_ele(nums)}")

if __name__=="__main__":
    main()
            