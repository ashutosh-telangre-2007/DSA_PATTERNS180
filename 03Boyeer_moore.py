# PROGRAM TO FIND MAJORITY ELEMENT USING BOOYER MOORE MOST VOTING ALGORITHM

class Solution:
    def majority_ele(self,li:int):
        
        count = 0
        candidate = None
        
        # Booyer-Moore most voting algorithm
        
        for num in li:
            if count==0:
                candidate = num
                count=1
            
            if candidate==num:
                count+=1
            else:
                count-=1
                
        
        # verify
        if li.count(candidate) > len(li)/2:
            return candidate
        else:
            return None
    

def main():
    
    n = int(input("Enter no. of element : "))
    print("Enter elements : ")
    li = [int(input()) for _ in range(n)]
    
    sol = Solution()
    
    print(f"MAJORITY ELEMENT {sol.majority_ele(li)}")

if __name__=="__main__":
    main()
        
        