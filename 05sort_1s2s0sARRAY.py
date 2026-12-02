# PROGRAM TO SORT THE ARRAY CONTAINING 0S , 1S AND 2S  USING BETTER SOLUTION

class Solution:
    def sortA(self,nums:list):
        
        n = len(nums)
        
        count0 = 0
        count1 = 0
        
        for i in range(n):
            if nums[i]==0:
                count0+=1
            if nums[i]==1:
                count1+=1
           
        
        # THREE SEPARATE LOOPS TO OVERWRITE THE ARRAY 
        
        # OVERWRITING 0'S
        for i in range(count0):
            nums[i] = 0
        
        # OVERWRITING 1's
        for j in range(count0,count0+count1):
            nums[j] = 1
            
        # OVERWRITING 2's
        for k in range(count0+count1,n):
            nums[k] = 2
        
        return nums

def main():
    
    n = int(input("Enter the no. of elements : "))
    print("Enter elements : ")
    
    li = []
    
    try :
        for i in range(n):
            val = int(input())
            if val not in (1,2,0):
                raise ValueError("VALUE MUST BE ZERO , ONE OR TWO ")
            li.append(val)
    except ValueError as e:
        print(f"\nError : {e}")
    
    sol = Solution()
    
    print(f"\nSORTED ARRAY : {sol.sortA(li)}")

if __name__=="__main__":
    main()