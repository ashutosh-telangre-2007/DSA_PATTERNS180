# SORTING THE 1's , 2's and 0's ARRAY USING THE DUTCH NATIONAL FLAG ALGORITHM

class Solution:
    def sortA(self,nums:list):
        
        n = len(nums)
        
        low = 0
        mid = 0
        high = n-1
        
        while mid<=high:
            
            if nums[mid]==0:
                nums[mid],nums[low] = nums[low],nums[mid] # swap(mid 1,low 2/0)
                mid+=1                                    # increment mid because [low..mid-1 --> 1]
                low+=1                                    # increment low because [0...low-1 ---> 0]            elif nums[mid]==1:
            elif nums[mid]==1:
                mid+=1                                    # increment mid because [low..mid-1 --> 1]
            else:
                nums[mid],nums[high] = nums[high],nums[mid] # swap(mid 2 ,high 1/0)
                high-=1                                  # decrement high because [high+1..n --->2]
        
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

        