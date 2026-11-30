# PROGRAM TO FINDING THE MAJORITY ELEMENT BY N//3 USING BRUTE FORCE APPROACH

class Solution:
    
    def majority_ele(self,nums:list):
        
        ls = []
        n = len(nums)
        
        for i in range(n):
            if nums[i] not in ls:  # avoid iterating for same element 
                
                count = 0
                
                for j in range(n):
                    
                    if nums[i]==nums[j]:
                        count+=1
                    
                if count>n//3:
                    ls.append(nums[i])
                
            if len(ls)==2:
                break
        
        return ls

def main():
    

    
    
    n = int(input("Enter no. of elements : "))
    print("Enter elements : ")
    li = [int(input()) for _ in range(n)]
    
    sol = Solution()
    
    print(f"\nMAJORITY ELEMENTS : {sol.majority_ele(li)}")

if __name__=="__main__":
    main()
        
                