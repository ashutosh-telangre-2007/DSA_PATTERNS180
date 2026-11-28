# PROGRAM TO FIND MAJORITY ELEMENT USING HASH MAP WHICH IS OUR DICTIONARY

class Solution:
    def majority_ele(self,li:list)->int:
        
        count = {}
        
        n = len(li)
        
        for num in li:
            if num in count:
                count[num]+=1
            else:
                count[num]=1
        
        for key,value in count.items():
            if value > n/2:
                return key
        
        return -1

def main():
    
    n = int(input("Enter no. of element : "))
    print("Enter elements : ")
    li = [int(input()) for _ in range(n)]
    
    sol = Solution()
    
    print(f"MAJORITY ELEMENT {sol.majority_ele(li)}")

if __name__=="__main__":
    main()