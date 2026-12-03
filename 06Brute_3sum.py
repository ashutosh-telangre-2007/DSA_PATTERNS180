# SOLVING THE 3SUM PROBLEM USING BRUTE FORCE APPROACH

class Solution:
    def triplet(self,nums:list):
        
        n = len(nums)
        
        st = set()
        for i in range(n):
            for j in range(i+1,n):
                for k in range(j+1,n):
                    if (nums[i]+nums[j]+nums[k]) == 0:
                        
                        # STORING TRIPLETS INTO THE SET SO IT WONT STORE DUPLICATES
                        trip =tuple(sorted([nums[i],nums[j],nums[k]]))  
                        st.add(trip)
        
        print(st)

def main():
    
    li = [-1,0,1,2,-1,4]
    
    sol = Solution()
    
    sol.triplet(li)

if __name__=="__main__":
    main()
                        
                        
                        
                        