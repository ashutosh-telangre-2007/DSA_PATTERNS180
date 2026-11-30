# PROGRAM TO FIND MAJORITY ELEMENTS USING HASH MAP 
# we know we are looking for count > n//3 
# in > n//3 case max possibility of count is 2 

class Solution:
    def majority_ele(self,nums:list):
        
        counts = {}
        ls = []
        n = len(nums)
        
        for num in nums:
            if num in counts:
                counts[num]+=1
            else:
                counts[num] = 1
            
            if counts[num] > (n//3)+1:
                ls.append(num)
                                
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
        
        