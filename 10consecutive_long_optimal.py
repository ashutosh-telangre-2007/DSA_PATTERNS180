# PROGRAM TO FIND LONGEST CONSECUTIVE SEQUENCE LENGTH USING HASH SET

class Solution:
    def longeS(self,li:list):
        
        n = len(li)
        longest = 0
        
        hash_set = set()
        
        for num in li:
            hash_set.add(num)
        
        for ele in hash_set:
            if ele-1 not in hash_set:  # confirming that current element is starting point otherwise check next element 
                count = 0
                num = ele
                
                while num in hash_set:
                    count+=1
                    num+=1
                longest = max(count,longest)
        
        return longest

def main():
    
    n = int(input("Enter no. of elements : "))
    print("Enter elements : ")
    li = [int(input()) for _ in range(n)]
    
    sol = Solution()
    
    print(f"\nLongest Consecutive Sequence length  : {sol.longeS(li)}")

if __name__=="__main__":
    main()

            
            